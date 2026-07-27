# 📧 Spam Email Classifier

A Machine Learning project that classifies emails as **Spam** or **Not Spam** using Natural Language Processing and Machine Learning techniques.

## 📌 Project Overview

Spam emails are unwanted messages that may contain advertisements, scams, or malicious content.

This project uses email text to train machine learning models that can automatically classify messages as:

- `0` → Not Spam
- `1` → Spam

Two machine learning algorithms were trained and compared:

- Multinomial Naive Bayes
- Support Vector Machine (SVM)

The SVM model achieved the best accuracy of approximately **99%**.

## 📊 Dataset

The project uses a spam email dataset containing:

- 5,728 email messages
- 4,360 non-spam emails
- 1,368 spam emails

The dataset contains two columns:

- `text` → Email content
- `spam` → Target label

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Support Vector Machine (SVM)
- Joblib
- Streamlit
- Matplotlib
- Seaborn

## 🔄 Project Workflow

1. Load the dataset
2. Explore and analyze the data
3. Check the distribution of spam and non-spam emails
4. Split the data into training and testing sets
5. Convert text into numerical features using TF-IDF
6. Train a Multinomial Naive Bayes model
7. Train an SVM model
8. Compare model performance
9. Test the model with new email messages
10. Save the trained model
11. Deploy an interactive Streamlit application

## 📈 Model Performance

| Model | Accuracy |
|---|---|
| Multinomial Naive Bayes | 98% |
| Support Vector Machine (SVM) | 99% |

The SVM model was selected as the final model because it achieved better accuracy on the test dataset.

## 🖥️ Streamlit Application

The application allows users to enter an email message and classify it as:

- 🚨 Spam
- ✅ Not Spam

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Priyahasini1107/Spam_Email_Classifier
````

### 2. Navigate to the project folder

```bash
cd Spam_Email_Classifier
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
Spam_Email_Classifier/
│
├── app.py
├── spam_email_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
└── README.md
```

## 🎯 Future Improvements

* Add email probability/confidence scores
* Improve the user interface
* Add more datasets
* Deploy the application online
* Add email file upload functionality

## 👩‍💻 Author

**B. Priya Hasini**

B.Tech Artificial Intelligence and Data Science Student
