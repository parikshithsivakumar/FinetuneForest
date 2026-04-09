from transformers import pipeline

# Load the pre-trained RoBERTa model and tokenizer for sentiment analysis
sentiment_pipeline = pipeline(
    'sentiment-analysis',
    model=r'C:\DriveE\nlp\models\saved_models\roberta_model',
    tokenizer=r'C:\DriveE\nlp\models\saved_models\roberta_model'
)

# Function to predict sentiment
def predict_sentiment(text):
    return sentiment_pipeline(text)
