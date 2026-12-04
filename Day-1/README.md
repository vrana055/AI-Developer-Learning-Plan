# Day 1: What AI/ML/DL/GenAI are, plus your first classifier

**Time:** about 1.5 to 2 hours (45 min learn, 60 to 75 min build)

## Files in this folder

- [01-ai-ml-dl-genai.md](01-ai-ml-dl-genai.md): how the terms nest, with examples
- [02-supervised-unsupervised-reinforcement.md](02-supervised-unsupervised-reinforcement.md): the three learning types
- [04-train-val-test-overfitting.md](04-train-val-test-overfitting.md): data splits, overfitting, underfitting
- [03-diagrams.md](03-diagrams.md): Mermaid diagrams summarizing everything above
- [iris_classifier.py](iris_classifier.py): the Colab build (Iris + KNN)
- [overfitting_demo.py](overfitting_demo.py): draws underfit vs good fit vs overfit ([overfitting_demo.png](overfitting_demo.png))

## Learn (about 45 min)

1. How AI, ML, DL and GenAI nest
2. Supervised vs unsupervised vs reinforcement learning
3. Train/validation/test splits and overfitting

Suggested sources: Google's *Machine Learning Crash Course* intro modules, or StatQuest's "Machine Learning Fundamentals" videos.

## Build (about 60 to 75 min)

Run [iris_classifier.py](iris_classifier.py) in [Google Colab](https://colab.research.google.com), then experiment:

1. Change `n_neighbors` to 1, 15 and 50. Compare train and test accuracy. When do they diverge?
2. Change `test_size` to 0.5 and see how stable the results are.
3. Swap in `LogisticRegression` or `DecisionTreeClassifier` and compare.
4. Read the confusion matrix. Which two classes get confused, and why might that be?

## End-of-day check

- What's the difference between ML and traditional programming?
- Why do we hold out a test set?
- What does a high train score with a low test score tell you?

## Notes (what surprised you)

-
