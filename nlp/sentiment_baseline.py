"""NLP baseline for financial headlines; requires scikit-learn."""
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
def build_sentiment_model(): return make_pipeline(TfidfVectorizer(ngram_range=(1,2),max_features=30000),LogisticRegression(max_iter=1000))
