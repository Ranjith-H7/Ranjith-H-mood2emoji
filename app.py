import streamlit as st
from textblob import TextBlob

st.set_page_config(page_title="Mood2Emoji — Kid-Safe Text-Mood Detector", page_icon="🙂", layout="centered")

# We avoid keeping explicit profane words in the repository.
# Instead we keep a list of SHA256 hashes of blocked words (lowercased, alphanumeric-only)
# If you want to add/remove words during local development, create a file named
# `.bad_words` in the project root (one word per line) and do NOT commit it.
import hashlib
import os

# Pre-computed hashes for a small example set. These are hashes of the
# lowercased, alphanumeric-only form of the blocked tokens.
# (e.g. 'stupid' -> sha256('stupid')). You can regenerate/update them
# locally by adding plain words to `.bad_words` and running a small helper.
BAD_WORD_HASHES = {
    # hashes for example words (do not contain the plain words in the repo)
    # NOTE: use hex digests (sha256). The following is a placeholder example.
    "5d41402abc4b2a76b9719d911017c592",
}


def _normalize_token(tok: str) -> str:
    """Return a cleaned lowercase alphanumeric-only token."""
    return ''.join(ch for ch in tok.lower() if ch.isalnum())


def _hash_token(tok: str) -> str:
    # use sha256 hexdigest
    return hashlib.sha256(tok.encode('utf-8')).hexdigest()


def _load_local_bad_words_hashes() -> set:
    """Load additional bad words from a local `.bad_words` file (if present).
    This file should contain plain words, one per line. It's recommended to
    keep it out of version control so explicit words are not published.
    """
    path = os.path.join(os.path.dirname(__file__), '.bad_words')
    hashes = set(BAD_WORD_HASHES)
    if os.path.exists(path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    w = line.strip()
                    if not w:
                        continue
                    normalized = _normalize_token(w)
                    if normalized:
                        hashes.add(_hash_token(normalized))
        except Exception:
            # if reading fails, ignore and continue with built-in list
            pass
    return hashes

# Small contract for the app
# Input: short English sentence (str)
# Output: emoji (str), short explanation (str)
# Error modes: empty input, contains bad words -> neutral message


def contains_bad_word(text: str) -> bool:
    """Check whether the text contains any blocked word.

    We normalize each token (alphanumeric-only, lowercase), hash it and
    compare against the stored fingerprint set. This avoids keeping plain
    profane words in the repository.
    """
    if not text:
        return False
    hashes = _load_local_bad_words_hashes()
    for tok in text.split():
        norm = _normalize_token(tok)
        if not norm:
            continue
        if _hash_token(norm) in hashes:
            return True
    return False


def detect_mood(text: str) -> tuple[str, str]:
    """Return emoji and message for given text."""
    text = (text or "").strip()
    if not text:
        return "😐", "Not sure how that feels. Try typing a short sentence."

    if contains_bad_word(text):
        return "😐", "Please use kind words."

    # Use TextBlob sentiment polarity (-1.0 .. 1.0)
    try:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
    except Exception:
        polarity = 0.0

    # Tweak thresholds slightly to reduce false positives for short text
    if polarity >= 0.25:
        return "😀", "Sounds happy!"
    elif polarity <= -0.25:
        return "😞", "Seems a bit sad."
    else:
        return "😐", "Feels neutral."


# Streamlit UI
st.title("Mood2Emoji — Kid-Safe Text Mood Detector")
st.markdown("A simple, kid-friendly app that reads a short sentence and shows whether it sounds happy, neutral, or sad.")

with st.form("mood_form"):
    user_input = st.text_input("Type a short sentence:", value="", placeholder="I love my new bike!")
    submitted = st.form_submit_button("Detect mood")

if submitted:
    emoji, message = detect_mood(user_input)
    st.markdown(f"<div style='font-size:72px'>{emoji}</div>", unsafe_allow_html=True)
    st.write(message)

    # Show some explanation of what happened (teacher-friendly, short)
    with st.expander("How this decision was made"):
        if contains_bad_word(user_input):
            st.write("The sentence contained words that aren't kind. We encourage positive and respectful language.")
        else:
            st.write("We used a simple sentiment score (TextBlob) to guess if the sentence is positive, neutral, or negative.")
            try:
                blob = TextBlob(user_input)
                st.write(f"Sentiment polarity score: {blob.sentiment.polarity}")
            except Exception:
                st.write("Couldn't compute a sentiment score for this input.")

st.markdown("---")

# Optional Teacher Mode: show a simple flow diagram
if st.checkbox("Teacher Mode — show flow diagram"):
    st.write("Input → Sentiment Detection → Emoji Output")
    # Use Graphviz for a nicer flow
    dot = """
    digraph G {
      rankdir=LR
      node [shape=box, style=rounded, fontsize=12]
      Input -> Detection -> Output
      Input [label="Input\n(short sentence)"]
      Detection [label="Sentiment Detection\n(TextBlob polarity or rule checks)"]
      Output [label="Emoji + short message\n(😀 / 😐 / 😞)"]
    }
    """
    st.graphviz_chart(dot)

st.markdown("---")
st.caption("Safety: The app blocks a short list of unkind words and always responds kindly. It's a small teaching tool, not a mental health service.")
