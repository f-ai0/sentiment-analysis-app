import streamlit as st
from textblob import TextBlob

st.set_page_config(page_title="Sentiment Analysis", page_icon="🧠")

st.title("🧠 Sentiment Analysis App")
st.write("Analyze the sentiment of your text using AI")

text = st.text_area("Enter your text here:")

if st.button("Analyze"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity

        if polarity > 0:
            st.success("Positive 😊")
        elif polarity < 0:
            st.error("Negative 😡")
        else:
            st.info("Neutral 😐")

        st.write("Polarity score:", polarity)
