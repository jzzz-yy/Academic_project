# IMDB Movie Review Sentiment Analysis

A binary text classification project that predicts whether movie reviews from the 50,000-review IMDB dataset are **positive** or **negative** using a neural network built with TensorFlow and Keras.

## Overview
- **Dataset:** IMDB Movie Reviews (50,000 reviews, top 50,000 words, padded to a max length of 200 tokens).
- **Model Architecture:**
  - `Embedding` (128-dimensional trainable word embeddings)
  - `GlobalAveragePooling1D`
  - `Dense` (24 units, ReLU) + `Dropout` (0.2) to reduce overfitting
  - `Dense` (1 unit, Sigmoid) for binary output
- **Results:** Achieves **~85.2% test accuracy** on the IMDB test set.

## Built With
- Python 3
- TensorFlow / Keras
- NumPy
- Google Colab / Jupyter Notebook

## To Run
1. Open the `.ipynb` notebook in **Google Colab** or **Jupyter Notebook**.
2. Install dependencies if running locally:
   ```bash
   pip install tensorflow numpy
