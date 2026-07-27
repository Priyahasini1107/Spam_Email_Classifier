import streamlit as st
import joblib

model = joblib.load("spam_email_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

st.title("📧 Spam Email Classifier")

email_text = st.text_area(
    "Enter your email message:",
    height=200
)

if st.button("Check Email"):

    if email_text.strip() == "":
        st.warning("Please enter an email message.")

    else:
        email_tfidf = vectorizer.transform([email_text])
        prediction = model.predict(email_tfidf)[0]

        if prediction == 1:
            st.error("🚨 This email is SPAM!")
        else:
            st.success("✅ This email is NOT SPAM!")