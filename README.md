# Student Introduction Evaluation Tool

A rubric-based AI tool that evaluates a student’s spoken introduction using only the transcript.  
This project is submitted as part of the **Nirmaan Education AI Internship Case Study**.

---

## Overview

This tool analyzes a self-introduction transcript and scores it based on:
- Content & Structure
- Speech Rate (Words per Minute)
- Grammar
- Vocabulary Richness
- Clarity (Filler Word Usage)
- Engagement (Sentiment)

It returns:
- Total word count
- Score for each category
- Final score out of 100 (as per the given rubric)

---

## Problem Assumptions

The given case study includes **only transcripts**, not audio.  
Therefore, users **enter the estimated duration (seconds)** they would take to speak the transcript.

This enables accurate evaluation of **speech pace**, following real-world communication patterns.

---

## Tech Stack

| Feature | Tools Used |
|--------|------------|
| Programming Language | Python |
| NLP Processing | NLTK |
| Sentiment Scoring | VADER |
| UI Framework | Streamlit |
| Version Control | Git & GitHub |

This setup ensures fast, lightweight, and scalable performance.

---

## 🚀 How to Run Locally

### Clone Repository
```bash
git clone https://github.com/DilkhushYash/student-intro-evaluator.git
cd student-intro-evaluator
```
### Install Dependencies
```bash
pip install -r requirements.txt
```
### Download NLTK Tokenizers (only first time)
```bash
python -m nltk.downloader punkt
python -m nltk.downloader punkt_tab
```

### Run the App
```bash
streamlit run app.py
```

The Streamlit app will open in your browser automatically.

### Architecture

<img width="1180" height="628" alt="image" src="https://github.com/user-attachments/assets/d6ce3d0b-6221-4de8-ab12-ecd2ca8970ee" />


###  Screenshots

<img width="1364" height="619" alt="143319d0-4ea5-4e74-bd37-3909fbf1175b" src="https://github.com/user-attachments/assets/3cf3b58a-cea6-4014-a639-98b4706445bb" />

<img width="1019" height="500" alt="9c0e495d-9208-4c95-a4cc-1acbfbe6479e" src="https://github.com/user-attachments/assets/e018257e-26e7-4759-a784-c3f14b9db923" />

### Author

Yash Dilkhush


