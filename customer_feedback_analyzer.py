import pandas as pd

# Sample feedback dataset
feedback_data = {
    "Customer": ["Aman", "Riya", "Rahul", "Priya", "Ankit"],
    "Feedback": [
        "The product is excellent and easy to use",
        "Very bad experience with customer support",
        "Good quality and fast delivery",
        "The service was terrible",
        "Amazing product and great support"
    ]
}

# Create DataFrame
df = pd.DataFrame(feedback_data)

# Positive and negative keywords
positive_words = [
    "excellent", "good", "great", "amazing", "fast", "easy"
]

negative_words = [
    "bad", "terrible", "poor", "worst"
]

# Sentiment analysis function
def analyze_sentiment(text):
    text = text.lower()

    positive_score = sum(word in text for word in positive_words)
    negative_score = sum(word in text for word in negative_words)

    if positive_score > negative_score:
        return "Positive"
    elif negative_score > positive_score:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
df["Sentiment"] = df["Feedback"].apply(analyze_sentiment)

# Display results
print("\nCustomer Feedback Analysis\n")
print(df)

# Summary
print("\nSummary Report")
print(df["Sentiment"].value_counts())