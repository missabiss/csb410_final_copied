import tensorflow as tf

def build_nlp_model():
    pass

def load_nlp_model(path="models/best_nlp.keras"):
    return tf.keras.models.load_model(path)

def analyze_text(model, texts, tokenizer_path="models/tokenizer.pkl"):
    """
    texts: list of recipe/review strings
    returns: sentiment, topic probs, or embedding
    """
    pass
