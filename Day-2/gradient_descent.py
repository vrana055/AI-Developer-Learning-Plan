"""Gradient descent for linear regression in plain NumPy.

Run locally (python gradient_descent.py) or paste into Google Colab.
Learns w and b so that y = w * x + b fits noisy data generated from y = 3x + 2.
"""
import numpy as np

rng = np.random.default_rng(0)
x = rng.uniform(0, 10, 100)
y = 3 * x + 2 + rng.normal(0, 1.0, x.size)  # true w=3, b=2, plus noise

w, b = 0.0, 0.0
lr = 0.01       # learning rate: try 0.001, 0.05, 0.12
epochs = 500

for epoch in range(epochs):
    pred = w * x + b
    error = pred - y
    loss = np.mean(error ** 2)          # MSE
    dw = np.mean(2 * error * x)         # gradient of loss w.r.t. w
    db = np.mean(2 * error)             # gradient of loss w.r.t. b
    w -= lr * dw
    b -= lr * db
    if epoch % 50 == 0 or epoch == epochs - 1:
        print(f"epoch {epoch:3d}  loss {loss:10.4f}  w {w:6.3f}  b {b:6.3f}")

print(f"\nlearned: y = {w:.2f} * x + {b:.2f}   (true: y = 3 * x + 2)")
