# YouTube RAG Chat

Ask natural-language questions about any YouTube video and get answers grounded in its transcript — powered by LangChain, FAISS, HuggingFace embeddings, and an LLM via OpenRouter.

<!-- 🔗 **Live Demo:** [http://your-ec2-ip:8501](http://your-ec2-ip:8501) -->

## How it works

1. **Extract** — fetches English transcript via `youtube-transcript-api` (works from cloud servers, no bot detection).
2. **Chunk** — splits the transcript into overlapping 1 000-character chunks.
3. **Embed & Index** — embeds chunks with HuggingFace (`all-MiniLM-L6-v2`) and stores them in a FAISS vector store.
4. **Retrieve & Answer** — retrieves the top-k most relevant chunks and feeds them to an LLM with a RAG prompt.
5. **Chat UI** — Streamlit interface for interactive Q&A.

## Quick start

### Local (Python)

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/youtube-rag-chat.git
cd youtube-rag-chat

# 2. Create & activate a virtual environment
python -m venv env
env\Scripts\activate        # Windows
# source env/bin/activate   # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up API keys
cp .env.example .env
# Edit .env and add your real keys

# 5. Launch the Streamlit app
streamlit run streamlit_app.py
```

### Docker

```bash
# Build and run
docker-compose up --build

# Or manually
docker build -t youtube-rag-chat .
docker run -p 8501:8501 \
  -e HUGGINGFACEHUB_API_KEY=your_key \
  -e OPENAI_API_KEY=your_key \
  youtube-rag-chat
```

Open **http://localhost:8501** in your browser.

## Deploy to AWS (EC2)

1. Push image to **ECR**:
   ```bash
   aws ecr get-login-password --region <region> | docker login --username AWS --password-stdin <account>.dkr.ecr.<region>.amazonaws.com
   docker tag youtube-rag-chat:latest <account>.dkr.ecr.<region>.amazonaws.com/youtube-rag-chat:latest
   docker push <account>.dkr.ecr.<region>.amazonaws.com/youtube-rag-chat:latest
   ```

2. Launch **EC2** instance (Amazon Linux 2023, t2.micro or t3.small)

3. Open port **8501** in Security Group

4. SSH into EC2, install Docker, pull image, run:
   ```bash
   docker run -d --name rag-chat --restart unless-stopped \
     -p 8501:8501 \
     -e HUGGINGFACEHUB_API_KEY=your_key \
     -e OPENAI_API_KEY=your_key \
     <account>.dkr.ecr.<region>.amazonaws.com/youtube-rag-chat:latest
   ```

5. Access at `http://<ec2-public-ip>:8501`

## Environment variables

| Variable | Description |
|---|---|
| `HUGGINGFACEHUB_API_KEY` | [HuggingFace](https://huggingface.co/settings/tokens) Inference API token |
| `OPENAI_API_KEY` | [OpenRouter](https://openrouter.ai/keys) API key |

Create a `.env` file (see `.env.example`) — loaded automatically by `python-dotenv`.

## Project structure

```
youtube-rag-chat/
├── app/
│   ├── config.py               # Settings & constants
│   ├── main.py                 # Alt entry point
│   ├── ui/chat_ui.py           # Streamlit interface
│   ├── loaders/youtube_loader.py
│   ├── processing/text_splitter.py
│   ├── embeddings/embedder.py
│   ├── vectorstore/store.py
│   └── rag/qa_chain.py
├── data/
│   ├── transcripts/            # Cached transcripts
│   └── vectordb/               # Persisted FAISS indexes
├── streamlit_app.py            # Main entry point
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

## Key dependencies

| Package | Role |
|---|---|
| **youtube-transcript-api** | Fetch YouTube transcripts |
| **LangChain** | Orchestration (splitting, retrieval, chains) |
| **FAISS** | Vector search |
| **HuggingFace** | Embeddings via Inference API |
| **OpenRouter** | LLM (GPT-4, Claude, etc.) |
| **Streamlit** | Web UI |

## License

MIT

## License

MIT
