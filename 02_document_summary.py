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

#text = read_pdf("test.pdf")
#print(text)

def summarize_document(pdf_text:str) -> str:
    prompt = f"""

    Summarize the PDF document.

    Summarize Rules:
    - Explain the main purpose of document.
    - List the most important points in bullet points.
    - Remove unnecessary repetitions.
    - Do not add information that is not included in the text.
    - Highlight any important decisions, findings, or recommendations, if available.
    - Use professional and clear language.

    PDF document:
    {pdf_text}
    """
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "system",
                "content": """
                    You are an AI assistant that reads PDF documents,
                    stays faithful to the original text 
                    and produces professional summaries.
                    """
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        top_p=0.9,
        max_tokens=1500
    )

    return response.choices[0].message.content.strip()

pdf_path = "documents/test.pdf"
pdf_text = read_pdf(pdf_path)
summary = summarize_document(pdf_text)

print(summary)