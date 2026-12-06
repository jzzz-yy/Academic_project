# Decision Tree Classification & Visualization

A supervised machine learning notebook demonstrating how to train, evaluate, export, and visualize a Decision Tree classifier using scikit-learn, along with categorical data preprocessing on a Borrower dataset.

## Overview
- **Part 1 — Iris Dataset Classification:**
  - Loads the built-in Iris dataset and splits it into training (70%) and testing (30%) sets.
  - Trains a `DecisionTreeClassifier` and evaluates model accuracy (`1.00`).
  - Exports the tree's decision rules as text (`tree.export_text`) and saves them to `decistion_tree.log`.
  - Visualizes the full decision tree using `tree.plot_tree` and saves the figure to `decistion_tree.png`.
- **Part 2 — Borrower Dataset Preprocessing:**
  - Loads `Borrowers.csv` (`Tid`, `HomeOwner`, `MaritalStatus`, `AnnualIncome`, `DefaultedBorrower`).
  - Applies one-hot encoding (`pd.get_dummies` with `drop_first=True`) to categorical features (`HomeOwner`, `MaritalStatus`) to prepare the data for modeling.

## Built With
- Python 3
- scikit-learn
- Pandas & NumPy
- Matplotlib
- Google Colab / Jupyter Notebook

## How to Run
1. Upload `Borrowers.csv` to your working directory (required for Part 2).
2. Install dependencies if running locally:
   ```bash
   pip install scikit-learn pandas numpy matplotlib
