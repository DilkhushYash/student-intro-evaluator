import streamlit as st
from scoring import evaluate

st.title("Student Introduction Evaluator (Rubric Based)")

transcript = st.text_area("Paste Introduction Transcript Here:")

duration = st.number_input("Duration of speech in seconds:", min_value=1, value=60)

if st.button("Evaluate"):
    if transcript.strip():
        result = evaluate(transcript, duration)

        st.subheader("Evaluation Results")
        st.write(f"Total Words: {result['total_words']}")

        st.write("Scores:")
        st.write(f"Content & Structure: {result['content_structure']} / 40")
        st.write(f"Speech Rate: {result['speech_rate']} / 10")
        st.write(f"Grammar: {result['grammar']} / 10")
        st.write(f"Vocabulary (TTR): {result['vocabulary']} / 10")
        st.write(f"Clarity (Filler Words): {result['clarity']} / 15")
        st.write(f"Engagement (Sentiment): {result['engagement']} / 15")

        st.success(f"Final Score: {result['final_score']} / 100")
    else:
        st.error("Please paste a transcript before evaluating!")
