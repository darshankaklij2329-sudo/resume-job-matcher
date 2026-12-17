# AI Resume–Job Match Analyzer

Upload a resume, paste a job description, and get a similarity score, skill gaps, and answers that cite resume lines.

## How it works
PDF → text chunks → MiniLM embeddings → similarity score. Questions: ChromaDB retrieval → LLM answer (RAG).

## Run
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Windows: copy .env.example .env
streamlit run app.py
```
In `.env`, add the key, base URL and model name from any OpenAI-compatible provider. The score works without a key.

Test: `python -m pytest` · Evaluate: `python evaluate.py`

## Limitations
- Skill matching uses a fixed keyword list and ignores phrases like "no Python".
- The score is not a hiring decision. Scanned PDFs are not supported.
- Retrieved resume text is sent to the LLM provider.

## Results
TODO: add your results on at least 20 labeled pairs, plus screenshots.
