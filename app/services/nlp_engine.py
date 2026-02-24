import spacy
from collections import Counter
from typing import Dict, Any, List
import string
import math

# Sumy imports
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

# Load models outside of the function to avoid reloading on every call
MODELS = {
    "fr": "fr_core_news_sm",
    "en": "en_core_web_sm"
}

_loaded_models = {}

def get_nlp(lang: str = "en"):
    """Helper to load and cache spaCy models."""
    model_name = MODELS.get(lang, MODELS["en"])
    if model_name not in _loaded_models:
        try:
            nlp = spacy.load(model_name)
        except OSError:
            # Fallback to blank model if the specific one fails
            try:
                nlp = spacy.blank(lang)
            except:
                nlp = spacy.blank("en")
        
        # Ensure a sentencizer is in the pipeline
        if "sentencizer" not in nlp.pipe_names and "parser" not in nlp.pipe_names:
            nlp.add_pipe("sentencizer")
            
        _loaded_models[model_name] = nlp
    return _loaded_models[model_name]

def detect_language(text: str) -> str:
    """
    Simple heuristic to detect language (FR vs EN).
    """
    fr_stop_words = {"le", "la", "les", "un", "une", "des", "et", "est", "dans", "en"}
    en_stop_words = {"the", "a", "an", "and", "is", "in", "to", "of", "it"}
    
    words = text.lower().split()
    fr_count = sum(1 for w in words if w in fr_stop_words)
    en_count = sum(1 for w in words if w in en_stop_words)
    
    return "fr" if fr_count > en_count else "en"

def analyze_text(text: str) -> Dict[str, Any]:
    """
    Analyzes the given text and returns language, summary, keywords, and entities.
    Uses sumy for professional extractive summarization.
    """
    if not text or not text.strip():
        return {
            "language": "unknown",
            "summary": "",
            "keywords": [],
            "entities": []
        }

    lang = detect_language(text)
    nlp = get_nlp(lang)
    doc = nlp(text)

    # 1. Keywords extraction (spaCy)
    keywords_candidates = [
        token.text.lower() for token in doc 
        if token.pos_ in ("NOUN", "PROPN", "ADJ") 
        and not token.is_stop 
        and token.text not in string.punctuation
        and len(token.text) > 1
    ]
    word_frequencies = Counter(keywords_candidates)
    top_keywords = [word for word, count in word_frequencies.most_common(10)]

    # 2. Entities extraction (spaCy)
    entities = [
        {"text": ent.text, "label": ent.label_} 
        for ent in doc.ents
    ]

    # 3. Professional Summarization (Sumy)
    try:
        # Sumy expects a language it knows (english, french, etc.)
        sumy_lang = "french" if lang == "fr" else "english"
        
        parser = PlaintextParser.from_string(text, Tokenizer(sumy_lang))
        stemmer = Stemmer(sumy_lang)
        summarizer = LsaSummarizer(stemmer)
        summarizer.stop_words = get_stop_words(sumy_lang)

        # Get top 3 sentences
        sumy_summary = summarizer(parser.document, 3)
        summary = " ".join([str(sentence) for sentence in sumy_summary])
        
    except Exception as e:
        # Fallback to the first 3 sentences if sumy fails
        sentences = list(doc.sents)
        summary = " ".join([sent.text.strip() for sent in sentences[:3]])

    return {
        "language": lang,
        "summary": summary,
        "keywords": top_keywords,
        "entities": entities
    }
