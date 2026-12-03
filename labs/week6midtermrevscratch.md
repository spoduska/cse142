# week6 Midterm Review - Self-test scratch

## Question 1

90% precision, 80% recall.

### Answer

Recall is P(flagged | fraud): only looks at fraudulent transactions.

Confusion Matrix: 

            flagged     unflagged
fraud       A           B
not fraud   C           D

Recall:     A / A + B\
Precision:  A / A + C

Bayes' Rule: $$P(\text{fraud }|\text{ flagged})=\frac{P(\text{flagged }|\text{ fraud})P(\text{fraud})}{P(\text{flagged})}$$

With 999 legitimate transactions per fraud, even a small false positive rate
makes far more false alarms than real catches. Here, precision falls below 1%

### Review

- The **confusion matrix** counts true positives (TP), false positives (FP),
false negatives (FN), and true negatives (TN). **Precision** = TP / (TP + FP) is
the fraction of flagged transactions that are fraud. **Recall** = TP / (TP + FN)
is the fraction of frauds that get flagged.
- Recall only involves the actual positives, so it doesn't change when positives
get rarer. Precisionmixes the two classes, so it does.
- **Accuracy** = (TP + TN) / total is misleading when one class is rare: on this
traffic, a detector that never flags anything is 99.9% accurate, with a recall
of 0.
- **F1** = 2 x precision x recall / (precision + recall), the harmonic mean, is
high only when both are high.
- Raising the threshold flags fewer examples: recall can only go down, and
precision usually goes up P(flagged | fraud), into a posterior,
P(fraud | flagged) (week 2, 1.5). In the **frequentist** view, a probability is
a long-run frequency, estimated by counting. In the **Bayesian** view, it's a
degree of belief, which evidence updates from the prior to the posterior.

## Question 2

300 penguins, each 20, split into train/test, 98% accuracy. 

Guess: Model underfits training data 

### Answer

Photos of the same penguins were in both sets.

>Every penguin has exactly one species, so a model that recognizes the
individual penguin(its markings, the place and the light of its photo session)
knows its specias, without learning what makes a Gentoo a Gentoo. With a random
split, nearly every penguin in the test set also had photos in the training set,
so the test set never measured performance on new penguins.

### Review

- The **training set** fits the parameters. The **dev set** (or
validation set) chooses the hyperparameters: $k, C, \gamma,$ the
depth of a tree, the learning rate... The **test set** is used
once, for the final measurement.
- A test set only measures generalization if it looks like the new
data the model will meet. Here, new data means new penguins, so
split **by penguin**: all the photos of a penguin go on the same
side. Week 5 split HC3 by question for the same reason.
- $k$**-fold cross-validation** splits the training data into $k$
folds, trains $k$ times with a different fold held out each time,
and averages the $k$ scores. The folds must be split by penguin too.
- Anything that lets the test set influence training breaks it:
choosing hyperparameters by test accuracy, or benchmark questions that ended up
in a model's training data (week 2, 2.3)

## Question 3

1-Nearest Neighbor

### Why Answer

Each training example is its own nearest neighbor, at distance 0,
so 1-NN reproduces every training label, even random ones. Logistic
regression (a few weights), a depth-1 tree (one question) and Naive
Bayes (a few probabilities per class) can't memorize thousands of
random labels, so their training accuracy stays near chance. On the
test set, all four are at chance: there's nothing to learn. Week 2
ran this experiment on the penguins.

### Review

- **Overfitting**: high training accuracy, much lower test accuracy, because the
model fit the noise. **Underfitting**: the model is too simple for the pattern,
so both accuracies are low.
- **Bias vs. variance**: a **high$-variance** model changes a lot when the
training set changes a little: 1-NN, a tree with no depth limit, an RBF kernel
with a large $\gamma$, an SVM with a large $C$. A **high-bias** model makes
strong assumptions, like a straight line or a single question, and tends to
underfit.
- Training accuracy alone says nothing about generalization: 1-NN gets 100% on
any training set. Always measure on held-out data.
- **KNN** predicts the majority label of the $k$ nearest training examples. A
small $k$ has high variance, a large $k$ gives smoother boundaries, and more
bias, and $k = n$ predicts the majority class everywhere. Choose $k$ with a dev
set.
- A model's **hypothesis space** is the set of functions it can learn. Its
**inductive bias** is what it assumes beyond the data, and that's what lets it
generalize: for KNN, nearby examples have the same label. Random labels break
every inductive bias, which is why all four models are at chance on the test
set.

## Question 4

A: The best-fit predictions change, because that feature is now 1,000 times
larger.

### Answer

B: The best-fit predictions don't change, but gradient descent may now diverge.

If that feature's weigth is divided by 1,000, every prediction is exactly the
same as before, so the least-squares fit doesn't change. Only that weight does,
and it gets 1,000 times smaller, not larger (D). But gradient descent now sees
a different problem: the weight has to be much smaller, while its gradient,
$\frac{2}{n}\sum_{i}{(\hat{y}_{i} - y_{i})}x_i$, is 1,000 times larger. Steps
that were fine before now overshoot, and the loss can blow up.

### Review

 - **Linear regression** predicts $\hat{y} = w \cdot x + b$, and minimizes the
 mean squared error (MSE), $L = \frac{1}{n}\sum_{i}{(\hat{y}_{i}-y_{i})^{2}}$.
 - **Gradient descent repeats $\theta \leftarrow \theta - \eta \frac{\del L}{\del \theta}$.
 If the learning rate $\eta$ is too small, training is slow. If it's too large,
 every step overshoots and the loss grows (week 3, 1.5)
 - **Batch** gradient descent uses the whole training set for each step,
 **stochastic** gradient (SGD) one example, and **mini-batch** a few. Smaller
 batches make cheaper, noisier steps, so the loss can go up on some steps.
- **Convexity**: the MSE is convex, and so is the log loss of logistic
regression. A convex loss has no local minimum other than the global one, so
with a small enough learning rate, gradient descent reaches the best fit from
any starting point. k-means (Question 10) has no such guarantee.
- **Feature scaling: z-scores (subtract the training set's mean, divide by its
standard deviation) put all the features on the same sclae, so one learning rate
suits every weight. Distance-based models need them too, like KNN and k-means.
Decision trees don't: rescaling a feature just rescales the tree's thresholds
(Question 9).   