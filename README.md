# Skill Gap Analyzer

Compares a resume with a job description, scores the match, and builds a learning roadmap.

## Run
```
pip install -r requirements.txt
streamlit run app.py
```

## How it works
- `analyzer.py`: keyword and alias matching over a skill taxonomy, priority by frequency in the job post, roadmap tips
- `app.py`: Streamlit UI (PDF/TXT upload, report download)

## Ideas to extend
Add more skills in `SKILLS`, or replace matching with spaCy / sentence embeddings.
