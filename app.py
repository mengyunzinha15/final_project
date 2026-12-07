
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

situations = {
    "restaurant": {
        "title": "At the Restaurant",
        "description": "Learn how to order food and talk to waiters."
    },
    "hospital": {
        "title": "At the Hospital",
        "description": "Learn useful expressions when visiting a doctor."
    },
    "home": {
        "title": "At Home",
        "description": "Practice everyday conversations at home."
    },
    "school": {
        "title": "At School",
        "description": "Practice talking to classmates and teachers."
    },
    "shopping": {
        "title": "Shopping",
        "description": "Learn how to ask about prices and buy things."
    },
    "travel": {
        "title": "Traveling",
        "description": "Practice asking for directions and information."
    }
}


@app.route("/situations")
def situations_page():
    return render_template("situations.html")


@app.route("/situations/<situation>")
def situation_detail(situation):
    selected = situations.get(situation)

    if selected is None:
        return "Situation not found", 404

    return render_template(
        "situation_detail.html",
        situation=selected
    )

if __name__ == "__main__":
    app.run(debug=True)


