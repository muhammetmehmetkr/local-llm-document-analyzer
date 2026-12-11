```powershell
docker pull vllm/vllm-openai:v0.10.2
```

```powershell
$env:HF_TOKEN="xxxxxxxxxxxxxxxxxx"
```

```powershell
docker run --rm --gpus all `
  -p 8000:8000 `
  -e HF_TOKEN=$env:HF_TOKEN `
  -v ${env:USERPROFILE}\.cache\huggingface:/root/.cache/huggingface `
  vllm/vllm-openai:v0.10.2 `
  --model google/gemma-3-1b-it `
  --host 0.0.0.0 `
  --port 8000 `
  --gpu-memory-utilization 0.75
  ```

```bash
pip install -r requirements.txt
```