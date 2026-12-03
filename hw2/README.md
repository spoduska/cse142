# CSE 142 Homework 2: Linear Classification Models

Sean Poduska

Perceptron (from scratch), LinearSVC, and LogisticRegression on two binary classification problems:

1. Spambase (UCI): spam detection, 57 given features.
2. English vs. Dutch: Universal Declaration of Human Rights sentences for training,
   plus 20 English and 20 Dutch sentences each for dev and test. Two feature sets:
   letters (fraction of letters made up by each character) and
   mine (function words, digraphs, average word length).

## Files

hw2.ipynb                                       all code and experiments
requirements.txt                                Python packages needed
universal-declaration/english.txt, dutch.txt    training text, one sentence per line
dev_en.txt, dev_nl.txt                          dev sentences
test_en.txt, test_nl.txt                        test sentences

## Setup

package requirements in requirements.txt. Spambase is downloaded from
UCI the first time load_spambase() runs.

## Running

Open jupyter lab, and run all cells top to bottom.
The cells, in order: Perceptron class and evaluation helpers, dataset loaders,
Perceptron experiments, scikit-learn SVM and LogReg, tuning of C and L1/L2, and a
final cell that scores all models on the test set once.

## Variants

Single Perceptron run: edit the settings cell (DATASET, FEATURES, ITERS, SHUFFLE,
SCALE, FINAL) and call main() in a new cell. DATASET is "spambase" or "language".
FEATURES is "letters" or "mine" (language only). FINAL = True also scores the test set.

Other Perceptron settings:
run(data, iters=20, shuffle=False, scale=True, seed=1, verbose=True)

Other sklearn settings:
run_sklearn(LinearSVC(C=0.1, max_iter=10000), data)
run_sklearn(LogisticRegression(C=10, max_iter=1000), data)

data is the tuple returned by load_data(dataset, features).

## Notes

Labels are +1 / -1 (spam = +1; English = +1, Dutch = -1). Confusion matrices have
rows = true class, columns = predicted class, in the order [-1, +1].

The Spambase split uses a fixed seed (SEED = 42), so results are repeatable.

The test set is only used in the final cell, and in main() when FINAL = True.
