# Day 2: Regression, loss functions, gradient descent

**Time:** about 1.5 to 2 hours

## Files in this folder

- [01-regression-loss-gradient-descent.md](01-regression-loss-gradient-descent.md): linear/logistic regression, loss, gradient descent
- [gradient_descent.py](gradient_descent.py): the build, gradient descent for linear regression in NumPy

## Learn

1. Linear and logistic regression
2. Loss functions (MSE, cross-entropy)
3. Gradient descent and the learning rate

Suggested sources: StatQuest "Gradient Descent, Step-by-Step" and Google's *Machine Learning Crash Course* (Linear regression, Gradient descent).

## Build

Run [gradient_descent.py](gradient_descent.py), then experiment:

1. Change `lr` to 0.001, 0.05 and 0.12. Which is too slow? Which diverges?
2. Change `epochs` to 5000. Does `b` reach 2? Why was it slow before?
3. Replace the full-data gradient with a mini-batch of 10 random points per step (SGD). How does the loss curve look?
4. Plot the loss per epoch with matplotlib.

## End-of-day check

- What does a loss function do?
- What does the learning rate control, and what goes wrong at both extremes?
- Why is a neural network "just gradient descent with more parameters"?

## Notes (what surprised you)

-
