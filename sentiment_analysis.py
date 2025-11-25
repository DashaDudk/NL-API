from google.cloud import language_v1

def analyze_sentiment(text):
    client = language_v1.LanguageServiceClient()

    document = language_v1.Document(
        content=text, type_=language_v1.Document.Type.PLAIN_TEXT
    )

    sentiment = client.analyze_sentiment(request={"document": document}).document_sentiment

    print(f"Text: {text}")
    print(f"Sentiment score: {sentiment.score}")
    print(f"Sentiment magnitude: {sentiment.magnitude}")

if __name__ == "__main__":
    sample_text = "I really love programming and learning new technologies!"
    analyze_sentiment(sample_text)
