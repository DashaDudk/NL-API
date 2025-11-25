from flask import Flask, render_template, request, redirect, url_for
from google.cloud import language_v1
import re

app = Flask(__name__)

history = []
notes = []

def analyze_sentiment(text):
    client = language_v1.LanguageServiceClient()
    document = language_v1.Document(
        content=text,
        type_=language_v1.Document.Type.PLAIN_TEXT
    )
    sentiment = client.analyze_sentiment(request={"document": document}).document_sentiment
    return sentiment.score, sentiment.magnitude

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        if "analyze_text" in request.form:
            text = request.form["analyze_text"]
            score, magnitude = analyze_sentiment(text)

            words = text.split()
            long_words = [w for w in words if len(w) > 2]

            if magnitude < 0.2 or not re.search('[a-zA-Z]', text) or len(long_words) == 0:
                mood_message = "⚠ The text is unclear, too short, or not in English."
            else:
                if score > 0.25:
                    mood_message = "😊 Positive"
                elif score < -0.25:
                    mood_message = "😔 Negative"
                else:
                    mood_message = "😐 Neutral"

            result = {
                "text": text,
                "score": round(score, 2),
                "magnitude": round(magnitude, 2),
                "mood": mood_message
            }
            history.append(result)
        elif "note_text" in request.form:
            note = request.form["note_text"]
            if note.strip():
                notes.append(note.strip())
            return redirect(url_for('index'))

    return render_template("index.html", result=result, history=history[::-1], notes=notes[::-1])

if __name__ == "__main__":
    app.run(debug=True)
