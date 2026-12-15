# Amazon Product Review Sentiment Analysis

## Project Overview

This project uses Machine Learning and Natural Language Processing (NLP) techniques to classify Amazon product reviews as **Positive** or **Negative**.

The project uses TF-IDF for text feature extraction and Logistic Regression for sentiment classification.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression
- Joblib

## Dataset

- **Dataset Name:** Cleanlab Amazon Reviews
- **Source:** https://huggingface.co/datasets/Cleanlab/amazon-reviews
- **License:** MIT (as listed on the dataset page)

The dataset contains product reviews with two sentiment labels:

- Positive
- Negative

## Project Workflow

1. Load the review dataset using Pandas.
2. Clean the review text and remove missing or duplicate records.
3. Convert text into numerical features using TF-IDF.
4. Split the dataset into training and testing sets.
5. Train a Logistic Regression model.
6. Evaluate model performance using Accuracy and F1-score.
7. Predict sentiment for new product reviews.
8. Save the trained model and TF-IDF vectorizer using Joblib.

## Model Performance

- Dataset Size: 5,000 reviews
- Training Samples: 4,000
- Testing Samples: 1,000
- Accuracy: 81.9%
- Positive F1-score: 0.8565

## Sample Predictions

| Review | Predicted Sentiment |
|---|---|
| This product is amazing and works perfectly! | Positive |
| Very bad quality. I am disappointed with this product. | Negative |

## Project Files

- `sentiment_analysis.py` – Main Python program
- `train.csv` – Training dataset
- `test.csv` – Additional test dataset file
- `sentiment_model.pkl` – Saved Machine Learning model
- `tfidf_vectorizer.pkl` – Saved TF-IDF vectorizer
- `requirements.txt` – Required Python libraries
- `README.md` – Project documentation
- `screenshots/` – Project screenshots

## How to Run

### 1. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 2. Run the project

```bash
python sentiment_analysis.py
```

## Output

The trained model predicts whether a product review expresses Positive or Negative sentiment.

The program also displays:

- Model accuracy
- Positive F1-score
- Classification report
- Confusion matrix
- Custom review predictions

The trained model and TF-IDF vectorizer are saved for future use.

## Future Improvements

- Develop a web application for sentiment prediction.
- Improve model performance.
- Test with more product reviews.
- Explore additional Machine Learning algorithms.

## Conclusion

This project helped me understand text preprocessing, TF-IDF vectorization, Machine Learning model training, model evaluation, and sentiment classification.

## Author

**Bhavashree V**

B.Tech – Artificial Intelligence and Data Science

## Dataset Acknowledgement

Thanks to Cleanlab for providing the Amazon Reviews dataset.

Dataset Source: https://huggingface.co/datasets/Cleanlab/amazon-reviews
