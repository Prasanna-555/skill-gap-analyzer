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
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/03a20b92-cf15-4169-9ba2-3ce31ca40dbb" />
<img width="1366" height="768" alt="Screenshot 2026-12-02 122819" src="https://github.com/user-attachments/assets/ca1a00e0-4094-4eea-9197-ea158b725205" />
