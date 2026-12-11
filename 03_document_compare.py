import os
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader
from pathlib import Path

load_dotenv()

base_url = os.getenv("VLLM_BASE_URL")
api_key = os.getenv("VLLM_API_KEY")
model_name = os.getenv("VLLM_MODEL")

# OpenAI client object
client = OpenAI(
    base_url=base_url,
    api_key=api_key
)

# Reading PDF Document
def read_pdf(pdf_path: str) -> str:
    path = Path(pdf_path)

    reader = PdfReader(str(path))
    pdf_text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text()

        if page_text:
            pdf_text += f"\n\n ----- Pages {page_number} -----\n"
            pdf_text += page_text

    pdf_text = pdf_text.strip()

    return pdf_text

COMPANY_A = "documents/comp_a.pdf"
COMPANY_B = "documents/comp_b.pdf"

def compare_document(document_a: str, document_b: str, user_question: str) -> str:
    prompt = f"""
    Two different company proposals are provided below.
    The user will ask a comparative question regarding these two proposal documents.

    Your task:
    Carefully understand the user's question and compare the proposals 
    from Company A and Company B only from the perspective requested by the user.

    **Response Guidelines:**

    - Base your answer exclusively on the information contained in the two provided proposal documents.
    - Do not add any information, assumptions, or estimates that are not explicitly stated in the documents.
    - Focus only on the comparison aspect requested by the user.
    - If the user asks about pricing, compare prices and payment terms.
    - If the user asks about timelines, compare delivery schedules and project durations.
    - If the user asks about support, compare maintenance, support, warranty, and SLA coverage.
    - If the user asks about scope, compare the included and excluded services and deliverables.
    - If the user asks about risks, identify ambiguities, missing information, and potential points of concern.
    - If the user requests a general comparison, evaluate pricing, timelines, scope, support, and risks together.
    - If a piece of information is available in one proposal but missing from the other, explicitly point this out.
    - Choose the response format according to the user's question.
    - Use bullet points, a concise comparison table, or a short concluding paragraph as appropriate.
    - In the conclusion, explain which proposal is more advantageous in each relevant aspect, providing reasons based strictly on the information in the documents.


    User question:
    {user_question}

    ====================
    DOCUMENT A - COMPANY A OFFER
    ====================
    {document_a}

    ====================
    DOCUMENT B - COMPANY B OFFER
    ====================
    {document_b}
    """

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {
            "role": "system",
            "content": """
                You are an AI assistant that carefully reviews proposal documents, 
                compares two documents and provides clear, professional responses.
                You base your answers exclusively on the information contained in the provided documents.
            """
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        top_p=0.9,
        max_completion_tokens=1200
    )

    return response.choices[0].message.content.strip()

a = read_pdf(COMPANY_A)
b = read_pdf(COMPANY_B)

while True:
    # User question
    user_question = input("Comparison question: ").strip()

    if user_question.lower() in ['q', 'quit']:
        break
    
    if not user_question:
        continue      

    # send documents and question to model
    answer = compare_document(a, b, user_question)    

    # Print answers on the terminal
    print(f"Model answer: \n{answer}")

"""
Which company offers better payment terms?
"""