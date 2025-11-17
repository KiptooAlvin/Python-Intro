import json

# Define the improved notebook
notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 🧠 Sentiment Analysis using Multiple Classifiers\n",
                "This notebook performs sentiment classification on tweets labeled as Positive (1.0), Negative (-1.0), or Neutral (0.0).\n",
                "We'll test several models — Logistic Regression, SVM, Random Forest, Naive Bayes, and Gradient Boosting — to compare performance."
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 📂 Step 1: Load and Inspect Data\n",
                "Import the necessary libraries and load the `Train.csv` and `Test.csv` files."
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": [
                "import pandas as pd\n",
                "import re\n",
                "from nltk.corpus import stopwords\n",
                "from sklearn.feature_extraction.text import TfidfVectorizer\n",
                "from sklearn.linear_model import LogisticRegression\n",
                "from sklearn.svm import LinearSVC\n",
                "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n",
                "from sklearn.naive_bayes import MultinomialNB\n",
                "from sklearn.metrics import classification_report\n",
                "\n",
                "# Load data\n",
                "train = pd.read_csv('Train.csv')\n",
                "test = pd.read_csv('Test.csv')\n",
                "\n",
                "print(train.head())"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 📊 Step 2: Explore Dataset\n",
                "Check how the target variable (`label`) is distributed."
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": [
                "print(train['label'].value_counts())"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 🧹 Step 3: Clean and Preprocess Text\n",
                "We'll remove punctuation, special characters, and stopwords, and convert text to lowercase."
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": [
                "stop_words = set(stopwords.words('english'))\n",
                "\n",
                "def clean_text(text):\n",
                "    text = str(text).lower()\n",
                "    text = re.sub(r'[^a-z\\s]', '', text)\n",
                "    text = ' '.join(word for word in text.split() if word not in stop_words)\n",
                "    return text\n",
                "\n",
                "train['clean_text'] = train['safe_text'].apply(clean_text)\n",
                "test['clean_text'] = test['safe_text'].apply(clean_text)\n",
                "\n",
                "train[['safe_text', 'clean_text']].head()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 🔢 Step 4: TF-IDF Vectorization\n",
                "Convert text data into numerical features for machine learning models."
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": [
                "vectorizer = TfidfVectorizer(max_features=5000)\n",
                "X_train = vectorizer.fit_transform(train['clean_text'])\n",
                "X_test = vectorizer.transform(test['clean_text'])\n",
                "y_train = train['label']"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 🤖 Step 5: Train Multiple Classification Models\n",
                "We'll compare different models and evaluate them using the training dataset."
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": [
                "models = {\n",
                "    'Logistic Regression': LogisticRegression(max_iter=200),\n",
                "    'Support Vector Machine': LinearSVC(),\n",
                "    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),\n",
                "    'Naive Bayes': MultinomialNB(),\n",
                "    'Gradient Boosting': GradientBoostingClassifier()\n",
                "}\n",
                "\n",
                "for name, model in models.items():\n",
                "    print(f'\\n⚙️ Training {name}...')\n",
                "    model.fit(X_train, y_train)\n",
                "    y_pred = model.predict(X_train)\n",
                "    print(f'\\n📊 {name} Classification Report:\\n')\n",
                "    print(classification_report(y_train, y_pred))"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 🏁 Step 6: Choose Best Model and Predict on Test Data\n",
                "After reviewing results, choose the model with the best F1-scores to predict the test dataset.\n",
                "Below, we'll use Logistic Regression as the default final model."
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": [
                "# Final Model (you can replace with the best performing one)\n",
                "final_model = LogisticRegression(max_iter=200)\n",
                "final_model.fit(X_train, y_train)\n",
                "\n",
                "# Predict on test data\n",
                "test_predictions = final_model.predict(X_test)\n",
                "\n",
                "submission = pd.DataFrame({\n",
                "    'tweet_id': test['tweet_id'],\n",
                "    'sentiment': test_predictions\n",
                "})\n",
                "\n",
                "submission.to_csv('submission.csv', index=False)\n",
                "print('✅ Submission file created successfully!')\n",
                "submission.head()"
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.x"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

# Save notebook
with open("Twitter_Classifier.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2)

print("✅ Notebook created: Twitter_Classifier.ipynb")
