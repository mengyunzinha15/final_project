# Bloomly 🌱

Bloomly is a language-learning app for vocabulary, pronunciation practice, quizzes, conversations, and everyday situations. It runs as a Streamlit web app, so you can open it in a browser without starting a Flask server.

## Run it locally

1. Install Python 3.9 or newer.
2. In a terminal, open the project folder.
3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

Streamlit will show a local browser address. Open that address to use Bloomly. The app is built for Streamlit hosting too; connect this repository to Streamlit Community Cloud, select `app.py` as the main file, and use `requirements.txt` for dependencies.

## Project structure

```text
final_project/
├── app.py                 # Streamlit application
├── requirements.txt       # Python dependencies
├── data/
│   ├── situations.py      # Practice scenarios, dialogue, and quizzes
│   └── vocabulary.py      # Language vocabulary
├── static/                # Original site stylesheet
└── templates/             # Original Flask templates (kept as reference)
```

Progress is currently held in the active Streamlit session, so it resets when that session ends.
