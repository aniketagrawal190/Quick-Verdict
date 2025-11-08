from transformers import pipeline

# Load BERT-based sentiment analysis model once
sentiment_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def summarize_reviews(reviews):
    if not reviews:
        return "No reviews found", "Neutral"

    # Run sentiment analysis on each review
    results = sentiment_pipeline(reviews)

    # Tally sentiment counts
    sentiment_counts = {"POSITIVE": 0, "NEGATIVE": 0}
    summary_lines = []

    for review, result in zip(reviews, results):
        label = result['label']
        score = result['score']
        sentiment_counts[label] += 1
        summary_lines.append(f"- {review[:120]}... → **{label}** ({score:.2f})")

    # Decide overall sentiment
    if sentiment_counts['POSITIVE'] > sentiment_counts['NEGATIVE']:
        overall_sentiment = "Positive"
    elif sentiment_counts['NEGATIVE'] > sentiment_counts['POSITIVE']:
        overall_sentiment = "Negative"
    else:
        overall_sentiment = "Neutral"

    summary = "\n".join(summary_lines)
    return summary, overall_sentiment
