# Linear/logistic regression, loss functions, gradient descent

The core loop of almost all ML, including LLMs: **guess, measure how wrong, adjust, repeat.**

---

## 1. Linear regression: predict a number

Fit a straight line to data: `prediction = w * x + b`

- `x`: the input (feature), e.g. house size in m²
- `w`: the weight (slope), how much the prediction changes per unit of x
- `b`: the bias (intercept), the prediction when x = 0

**Example:** price = 3000 * size + 20000. A 50 m² house is predicted at 170,000.

"Learning" means finding the `w` and `b` that fit the training data best. With many features it becomes `w1*x1 + w2*x2 + ... + b`.

---

## 2. Logistic regression: predict a category

Despite the name, it is **classification**. It computes a linear score, then squashes it into a probability between 0 and 1 with the **sigmoid** function:

```
score = w * x + b
probability = 1 / (1 + e^(-score))
```

- Probability above 0.5: predict class 1 (e.g. spam). Otherwise class 0.
- **Example:** spam filter. x = number of suspicious words, output = 0.92 means 92% likely spam.

| | Linear regression | Logistic regression |
|---|---|---|
| Predicts | A number | A probability, then a class |
| Output range | Any real number | 0 to 1 |
| Example | House price | Spam or not spam |
| Typical loss | Mean squared error | Cross-entropy (log loss) |

The sigmoid reappears in Day 3 as an activation function, and the cross-entropy loss is the same one LLMs train with.

---

## 3. Loss function: a score for "how wrong"

The model needs one number that says how bad its predictions are. That number is the **loss**. Lower is better. Training = making the loss small.

**Mean squared error (MSE)**, used for regression:

```
loss = average of (prediction - actual)^2
```

Worked example, true prices 100, 200, predictions 110, 180:
- errors: +10, -20
- squared: 100, 400
- MSE = (100 + 400) / 2 = **250**

Why square it? Errors do not cancel (+10 and -10 would sum to 0), and big mistakes are punished much more than small ones.

| Loss | Used for | Idea |
|---|---|---|
| MSE | Regression | Squared distance to the right number |
| MAE (mean absolute error) | Regression with outliers | Plain distance, less sensitive to outliers |
| Cross-entropy | Classification, LLMs | Penalizes confident wrong answers heavily |

---

## 4. Gradient descent: how the model improves

Picture the loss as a hilly landscape. Each `(w, b)` pair is a location, and the height is the loss. You are blindfolded on a hill and want the lowest valley.

**Strategy:** feel which way the ground slopes under your feet, then step downhill. Repeat.

- The **gradient** is the slope: how much the loss changes if you nudge `w` or `b`.
- The update rule, applied to every parameter:

```
w = w - learning_rate * gradient_of_loss_with_respect_to_w
```

The minus sign means "go downhill".

### The learning rate

The size of each step.

| Learning rate | What happens |
|---|---|
| Too small | Moves correctly but painfully slowly |
| Just right | Converges smoothly to the minimum |
| Too large | Overshoots, bounces around, or the loss **explodes** |

### One full training loop

1. Start with random (or zero) `w` and `b`
2. Predict for all training points
3. Compute the loss (MSE)
4. Compute the gradients
5. Update `w` and `b` a small step downhill
6. Repeat from step 2 for many **epochs** (passes over the data)

For MSE on `y = w*x + b` the gradients are:

```
dw = average of 2 * (pred - y) * x
db = average of 2 * (pred - y)
```

You will implement exactly this in about 20 lines of NumPy in the build.

### Variants (names you will see later)

- **Batch GD:** gradient from all data each step. Accurate, slow on big data.
- **Stochastic GD (SGD):** gradient from one example. Fast, noisy.
- **Mini-batch GD:** gradient from a small batch (32, 64...). The standard choice.
- **Adam:** a smarter optimizer that adapts the step size per parameter. Used for most neural nets and LLMs.

---

## 5. Why this matters beyond a toy line

- A neural network is the same thing with millions or billions of `w`s. **Backpropagation** (Day 3) is just an efficient way to compute all the gradients.
- LLM pretraining = gradient descent on cross-entropy loss, where the task is "predict the next token".
- Overfitting (Day 1) shows up here too: keep training and the train loss keeps falling while validation loss starts rising.

---

## Quick self-test

1. What does the loss function measure?
2. Why is the error squared in MSE?
3. Gradient descent step: `w = w - lr * grad`. Why the minus sign?
4. Your loss goes up and down wildly and then becomes `nan`. Likely cause?
5. Is logistic regression regression or classification?

<details>
<summary>Answers</summary>

1. How wrong the model's predictions are, as a single number. Training tries to minimize it.
2. So positive and negative errors do not cancel, and large errors are punished more than small ones.
3. The gradient points uphill (direction of increasing loss). We want to decrease the loss, so we move the opposite way.
4. The learning rate is too large, so each step overshoots and the loss diverges.
5. Classification. It outputs a probability that is turned into a class.
</details>
