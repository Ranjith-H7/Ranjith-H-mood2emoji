# Mood2Emoji — Kid-Safe Text Mood Detector

### 📘 Overview
Mood2Emoji is a small, kid-friendly Streamlit app that reads a short sentence and shows a simple mood indicator: happy (😀), neutral (😐), or sad (😞). It uses a lightweight sentiment approach (TextBlob) and a short bad-words filter to keep responses safe and appropriate for ages 12–16.

### 🚀 What it does
- Takes a short English sentence as input.
- Checks for unkind words (simple blocklist).
- Uses TextBlob sentiment polarity to decide if the sentence is positive, neutral, or negative.
- Shows an emoji and a one-line explanation like "Sounds happy!" or "Please use kind words.".
- Optional Teacher Mode: shows a simple flow diagram explaining how the app works.

### ⚙️ Requirements
- Python 3.9+
- The app uses only Streamlit and TextBlob.

### ⚠️ Local bad-words list (optional)
To avoid storing explicit profane words in the repository, the app supports a local-only file named `.bad_words` in the project root. Put one plain word per line in that file to block it (do not commit this file to GitHub). The app will load and hash those words at runtime to perform blocking.

### 🔧 Install
Create a virtual environment (recommended) and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux (zsh)
# On Windows use: .venv\Scripts\activate
pip install -r requirements.txt
```

> Note: TextBlob may use small internal models; the basic sentiment classifier works without extra downloads for simple cases.

### ▶️ Run the app

```bash
streamlit run app.py
```

Open the URL shown by Streamlit in your browser (usually http://localhost:8501).

### 🧠 Learning Goal (for students)
Students will learn how basic text sentiment detection works and discuss AI safety. They'll see how simple heuristics and small libraries can detect mood, and why AI can still make mistakes (sarcasm, context).

### ⏱ How to teach in 60 minutes (suggested)
- 10 min — Intro: what is sentiment/mood detection? Examples.
- 10 min — Demo: run the app and try example sentences.
- 20 min — Code walkthrough: open `app.py`, explain Input -> Detection -> Output and safety filter.
- 15 min — Hands-on: students modify the bad-words list or tweak thresholds and test.
- 5 min — Recap & discussion about limitations and when to ask for help.

### ⚠️ Known limitations
- Very simple approach: may misclassify sarcasm or complex language.
- Works best for short English sentences.
- Not a substitute for mental health support — only a classroom teaching tool.

### 🧩 Example sentences
- "I got a new puppy!" → 😀 "Sounds happy!"
- "I lost my pencil." → 😞 "Seems a bit sad."
- "Hello." → 😐 "Feels neutral."
- "You are stupid." → 😐 "Please use kind words."

### 🗂 Files in this folder
- `app.py` — main Streamlit app
- `requirements.txt` — dependencies (streamlit, textblob)
- `README.md` — this file
- `lesson_plan.pdf` — short lesson plan for ages 12–16 (PDF)

### ✏️ Credits & notes
This is original code written for a small classroom exercise. No paid APIs or large models are used.
