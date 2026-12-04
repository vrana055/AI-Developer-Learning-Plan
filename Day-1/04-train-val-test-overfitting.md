# Train/validation/test splits and overfitting

A model is only useful if it works on data it has **never seen**. Splitting your data is how you measure that honestly.

---

## 1. Why split the data at all?

Imagine a student who gets the exam questions in advance and memorizes the answers. A perfect score tells you nothing about whether they understand the subject.

A model is the same. If you test it on the data it trained on, a high score may just mean it memorized. So you hold some data back.

---

## 2. The three splits

| Split | Typical size | Used for | Analogy |
|---|---|---|---|
| **Train** | 60 to 80% | The model learns from it (`model.fit`) | Textbook and practice problems |
| **Validation** | 10 to 20% | Tune choices: `n_neighbors`, model type, hyperparameters | Mock exam |
| **Test** | 10 to 20% | One final, honest score at the end | The real exam |

```
All data (150 flowers)
├── Train       (e.g. 90)  -> fit the model
├── Validation  (e.g. 30)  -> compare settings, pick the best
└── Test        (e.g. 30)  -> report the final score, once
```

**The key rule:** the test set must never influence any decision. If you tweak the model until the test score looks good, the test set has become a second validation set and the score is no longer honest. This is called **test-set leakage**.

In the Iris build we use only train and test (`test_size=0.2`) to keep it simple. With more data and more tuning you add the validation split.

---

## 3. Overfitting and underfitting

- **Overfitting:** the model memorizes noise and quirks of the training data. Great on train, poor on new data.
- **Underfitting:** the model is too simple to capture the real pattern. Poor on both.
- **Good fit:** captures the pattern and generalizes.

| | Train score | Test score | Diagnosis |
|---|---|---|---|
| Underfit | Low | Low | Model too simple, or not enough signal |
| Good fit | High | High (close to train) | Generalizes |
| Overfit | Very high | Much lower | Memorized the training data |

**Mental picture:** fitting a curve through points. Same 12 noisy training points (blue dots), same true pattern (dashed gray, a sine wave), three models of increasing flexibility. The orange crosses are unseen test points.

![Underfit, good fit and overfit curves through the same points](overfitting_demo.png)

- **Underfit (left):** a straight line cannot bend, so it misses the wave. It is wrong on train and on test.
- **Good fit (middle):** a smooth curve follows the trend and ignores the noise. Train and test error are both low and close together.
- **Overfit (right):** the curve passes exactly through every blue dot (train error 0.000) but swings wildly between them. On the orange test points the error explodes. It learned the noise, not the pattern.

The script that draws it is [overfitting_demo.py](overfitting_demo.py). Run it in Colab and change the degrees (1, 3, 11) to see the effect.

### Examples

- **Spam filter:** it learns that the exact phrase "Dear Sir Bob" means spam because one training spam had it. New spam without that phrase gets through. That is overfitting.
- **Predicting house prices:** a model that only looks at the number of bedrooms ignores location and size. It is wrong everywhere. That is underfitting.
- **KNN with `n_neighbors=1`:** each prediction copies the single nearest training point, noise included. Train accuracy is 100% (each point is its own nearest neighbor), test accuracy is lower. This is the classic overfit, and you will see it in the Iris experiments.
- **KNN with `n_neighbors=50` on 120 training points:** each prediction averages over a huge neighborhood and blurs the boundaries. This tends to underfit.

---

## 4. What causes overfitting, and what helps

| Cause | Fix |
|---|---|
| Model too complex for the amount of data | Simpler model, fewer features |
| Too little training data | Get more data, augment it |
| Training too long (neural nets) | Early stopping |
| Noisy labels | Clean the data |
| Nothing discouraging complexity | Regularization (a penalty on complexity), dropout (Day 3) |

---

## 5. Common traps

- **Leakage:** information from the test set sneaks into training. Example: normalizing the whole dataset before splitting, or having the same customer in both train and test.
- **Tuning on the test set:** use validation for tuning, test only for the final number.
- **Unrepresentative splits:** if the split is not random or not stratified, one class may be missing from test. `stratify=y` in the Iris script keeps class proportions equal in both sets.
- **Time-series data:** never shuffle. Train on the past, test on the future.
- **Small datasets:** one split is noisy. Cross-validation (rotate which chunk is held out and average) gives a steadier estimate.

---

## 6. Connection to LLMs (a preview)

- Pretraining sets hold out text to measure loss on unseen data.
- **Benchmark contamination** is test-set leakage: a benchmark's questions appear in the training data, so the score overstates real ability.
- Evals (Day 40) are your own test set for an LLM app.

---

## In the Iris script

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
```

- `test_size=0.2`: 20% held out (30 of 150 flowers).
- `random_state=42`: makes the shuffle reproducible.
- `stratify=y`: keeps the same share of each species in both sets.

Then it prints train and test accuracy. Compare them as in section 3.

---

## Quick self-test

1. Train accuracy 99%, test accuracy 70%. What is the problem?
2. Train accuracy 55%, test accuracy 53%. What is the problem?
3. You try 10 model settings and keep the one with the best test score. What went wrong?
4. Why use `stratify=y`?
5. You are predicting next week's sales from past sales. Is a random shuffle split fine?

<details>
<summary>Answers</summary>

1. Overfitting. The model memorized the training data.
2. Underfitting. The model is too simple, or the features carry little signal.
3. Test-set leakage. You tuned on the test set, so its score is no longer honest. Use a validation set for choosing settings.
4. So each species appears in train and test in the same proportions as in the full data.
5. No. Shuffling lets the model peek at the future. Train on earlier weeks and test on later ones.
</details>
