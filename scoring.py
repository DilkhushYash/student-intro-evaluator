import re
import nltk
from collections import Counter
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

# Filler words list
FILLER_WORDS = ["um", "uh", "like", "you know", "so", "actually",
                "basically", "right", "i mean", "well", "kinda",
                "sort of", "okay", "hmm", "ah", "huh", "yeah"]

# Salutations for scoring
SALUTATIONS = {
    "hi": 2,
    "hello": 2,
    "good morning": 4,
    "good evening": 4,
    "good afternoon": 4,
    "hello everyone": 5
}

def preprocess(text):
    text = text.lower()
    words = nltk.word_tokenize(text)
    sentences = nltk.sent_tokenize(text)
    return text, words, sentences


# ░ CONTENT & STRUCTURE ░
def score_salutation(text):
    for s, score in SALUTATIONS.items():
        if text.startswith(s):
            return min(score, 5)
    return 0


def score_keywords(text):
    must_have = ["name", "age", "class", "school", "family", "father", "mother", "parents"]
    good_have = ["hobby", "like to", "enjoy", "dream", "goal", "fun fact"]
    score = 0

    for keyword in must_have:
        if keyword in text:
            score += 4  # must-have points

    for keyword in good_have:
        if keyword in text:
            score += 2  # good-to-have points

    return min(score, 30)  # max score as per rubric


def score_flow(text):
    flow_order = ["hello", "name", "age", "class", "hobby", "thank"]
    last_pos = -1
    for key in flow_order:
        pos = text.find(key)
        if pos != -1 and pos > last_pos:
            last_pos = pos
        else:
            return 0
    return 5


# ░ SPEECH RATE ░
def score_speech_rate(total_words, duration_sec):
    wpm = (total_words / duration_sec) * 60

    if wpm > 161:
        return 2
    elif 141 <= wpm <= 160:
        return 6
    elif 111 <= wpm <= 140:
        return 10
    elif 81 <= wpm <= 110:
        return 6
    else:
        return 2


# ░ GRAMMAR (Simplified heuristic) ░
def score_grammar(text, total_words):
    sentences = nltk.sent_tokenize(text)
    good_sentences = 0

    for s in sentences:
        if s[:1].isupper() and (s.endswith(".") or s.endswith("!")):
            good_sentences += 1

    ratio = good_sentences / len(sentences)

    if ratio >= 0.9:
        return 10
    elif ratio >= 0.7:
        return 8
    elif ratio >= 0.5:
        return 6
    else:
        return 4


# ░ VOCABULARY ░
def score_ttr(words):
    distinct = len(set(words))
    ttr = distinct / len(words)

    if ttr >= 0.9:
        return 10
    elif ttr >= 0.7:
        return 8
    elif ttr >= 0.5:
        return 6
    elif ttr >= 0.3:
        return 4
    else:
        return 2


# ░ CLARITY ░
def score_clarity(words):
    words_lower = [w.lower() for w in words]
    filler_count = sum(words_lower.count(w) for w in FILLER_WORDS)

    filler_rate = (filler_count / len(words)) * 100

    if filler_rate <= 3:
        return 15
    elif filler_rate <= 6:
        return 12
    elif filler_rate <= 9:
        return 9
    elif filler_rate <= 12:
        return 6
    else:
        return 3


# ░ ENGAGEMENT (Sentiment) ░
def score_engagement(text):
    pos = analyzer.polarity_scores(text)['pos']

    if pos >= 0.9:
        return 15
    elif pos >= 0.7:
        return 12
    elif pos >= 0.5:
        return 9
    elif pos >= 0.3:
        return 6
    else:
        return 3


# ░ FINAL EVALUATION WRAPPER ░
def evaluate(text, duration_sec):
    processed, words, sentences = preprocess(text)
    total_words = len(words)

    scores = {
        "total_words": total_words,
        "content_structure": score_salutation(processed) + score_keywords(processed) + score_flow(processed),
        "speech_rate": score_speech_rate(total_words, duration_sec),
        "grammar": score_grammar(text, total_words),
        "vocabulary": score_ttr(words),
        "clarity": score_clarity(words),
        "engagement": score_engagement(text),
    }

    scores["final_score"] = (
        scores["content_structure"]
        + scores["speech_rate"]
        + scores["grammar"]
        + scores["vocabulary"]
        + scores["clarity"]
        + scores["engagement"]
    )

    return scores
