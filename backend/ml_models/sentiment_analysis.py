from transformers import pipeline

class SentimentAnalyzer:
    def __init__(self):
        self.model = pipelin('sentiment-analysis')

    def analyze(self, text):
        return self.model(text)
