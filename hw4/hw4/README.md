CSE 142 Homework 4: K-Means, Gaussian Mixtures, and Document Clustering
Sean Poduska

Files

hw4.ipynb          all code
hw4_dataset.csv    animals data (weight kg, length cm)
mini_newsgroups/   2000 newsgroup posts, 100 from each of 20 groups
README.md          this file

Setup

Needs Python 3 with numpy, pandas, matplotlib, scikit-learn, and jupyterlab.
Notebook reads data from folder.

Running

Open hw4.ipynb in jupyter lab, and run all cells top to bottom.
It takes about 2 minutes. The newsgroups clustering cell is slow.

Variants

Every variant runs in the notebook. The animals and both newsgroup vectors
(counts and tf-idf) are each clustered with my K-Means, scikit-learn KMeans,
and scikit-learn GaussianMixture.

Notes

The newsgroups use the mini version of the dataset. The full version is too
large to fit in memory as a normal array.

GaussianMixture uses covariance_type="diag" on the newsgroups, since a full
covariance matrix would be 41488 x 41488 for each cluster.
