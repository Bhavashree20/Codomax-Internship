# Amazon Product Review Sentiment Analysis

## Project Overview
This project uses Machine Learning to classify Amazon product reviews as Positive or Negative.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression

## Project Workflow
1. Load the review dataset.
2. Clean the review text.
3. Convert text into numerical features using TF-IDF.
4. Split the dataset into training and testing sets.
5. Train a Logistic Regression model.
6. Evaluate model performance using Accuracy and F1-score.
7. Predict sentiment for new reviews.
8. Save the trained model and TF-IDF vectorizer.

## Model Performance
- Dataset Size: 5,000 reviews
- Training Samples: 4,000
- Testing Samples: 1,000
- Accuracy: 81.9%
- Positive F1-score: 0.8565

## Project Files
- `sentiment_analysis.py` – Main Python program
- `train.csv` – Training dataset
- `test.csv` – Test dataset
- `sentiment_model.pkl` – Saved ML model
- `tfidf_vectorizer.pkl` – Saved TF-IDF vectorizer
- `requirements.txt` – Required Python libraries

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python sentiment_analysis.py
```

## Output
The model predicts whether a product review expresses Positive or Negative sentiment.

## Conclusion
This project helped me understand text preprocessing, TF-IDF vectorization, Machine Learning model training, and sentiment classification.