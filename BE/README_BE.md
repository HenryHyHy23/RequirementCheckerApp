# BE Source Tree

Backend dùng **FastAPI + Ollama + ChromaDB** để phân tích requirement, lấy context bằng RAG, gọi local LLM và trả JSON cho frontend.

## Folder Structure

```txt
BE/
│  .env
│  .env.example
│  requirements.txt
│  README_BE.md
│
├─app/
│  ├─api/
│  ├─core/
│  ├─models/
│  ├─prompts/
│  ├─services/
│  └─main.py
│
├─data/
│  └─seed/
│
├─scripts/
│
└─storage/
   └─chroma/
```
