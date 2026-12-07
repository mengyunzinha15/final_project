
from flask import Flask, render_template, request
from data.vocabulary import vocabulary

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/learn", methods=["GET", "POST"])
def learn():
    language = request.values.get("language", "english")
    words = vocabulary.get(language, [])

    language_names = {
        "english": "English",
        "portuguese": "Portuguese",
        "french": "French",
        "spanish": "Spanish",
        "mandarin": "Mandarin Chinese",
        "japanese": "Japanese",
        "german": "German"
    }

    selected_language = language_names.get(language, "Language")

    return render_template(
    "learn.html",
    language=selected_language,
    words=words,
    language_code=language
)


@app.route("/vocabulary")
def vocabulary_page():
    language = request.args.get("language", "english")

    language_names = {
        "english": "English",
        "portuguese": "Portuguese",
        "french": "French",
        "spanish": "Spanish",
        "mandarin": "Mandarin Chinese",
        "japanese": "Japanese",
        "german": "German"
    }

    selected_language = language_names.get(language, "Language")
    words = vocabulary.get(language, [])

    return render_template(
        "vocabulary.html",
        language=selected_language,
        words=words,
        language_code=language
    )

@app.route("/pronunciation")
def pronunciation_page():
    language = request.args.get("language", "english")

    language_names = {
        "english": "English",
        "portuguese": "Portuguese",
        "french": "French",
        "spanish": "Spanish",
        "mandarin": "Mandarin Chinese",
        "japanese": "Japanese",
        "german": "German"
    }

    selected_language = language_names.get(language, "Language")
    words = vocabulary.get(language, [])

    return render_template(
        "pronunciation.html",
        language=selected_language,
        language_code=language,
        words=words
    )


@app.route("/exercises")
def exercises_page():
    language = request.args.get("language", "english")

    language_names = {
        "english": "English",
        "portuguese": "Portuguese",
        "french": "French",
        "spanish": "Spanish",
        "mandarin": "Mandarin Chinese",
        "japanese": "Japanese",
        "german": "German"
    }

    selected_language = language_names.get(language, "Language")
    words = vocabulary.get(language, [])

    return render_template(
        "exercises.html",
        language=selected_language,
        language_code=language,
        words=words
    )

@app.route("/conversation")
def conversation_page():
    language = request.args.get("language", "english")

    language_names = {
        "english": "English",
        "portuguese": "Portuguese",
        "french": "French",
        "spanish": "Spanish",
        "mandarin": "Mandarin Chinese",
        "japanese": "Japanese",
        "german": "German"
    }

    selected_language = language_names.get(language, "Language")

    return render_template(
        "conversation.html",
        language=selected_language,
        language_code=language
    )

if __name__ == "__main__":
    app.run(debug=True)


