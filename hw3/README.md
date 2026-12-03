# CSE 142 Homework 3: Naive Bayes and Decision Trees

Sean Poduska

Naive Bayes and a decision tree from scratch, on the UCI Mushroom and
Congressional Voting Records datasets.

## Setup

Needs numpy, pandas, scikit-learn, ucimlrepo, and jupyterlab.
The datasets are downloaded from UCI when the Setup cell runs.

## Running

Open hw3.ipynb in jupyter lab, and run all cells top to bottom.

## Variants

Run these in a new cell after running the notebook.
data is datasets["mushroom"] or datasets["votes"].

dev_accuracy(NaiveBayes(alpha=1), data)            alpha=0 is no smoothing
dev_accuracy(DecisionTree(), data)
dev_accuracy(DecisionTree(), data, shuffle=True)   shuffles the training data

BEST_ALPHA in the final cell sets the smoothing used for the test set.
SEED in the Setup cell changes the data split.
