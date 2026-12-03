# Supervised vs unsupervised vs reinforcement learning

The difference is **what feedback the learner gets**.

| | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Feedback | Correct answers (labels) | None | Rewards and penalties |
| Goal | Predict the label for new data | Find hidden structure | Learn the best actions |
| Analogy | Student with an answer key | Explorer with no map | Dog learning tricks with treats |

---

## 1. Supervised learning: learning from labeled examples

Every training example comes with the right answer. The model learns the mapping from input to answer, then predicts for new inputs.

**Two flavors:**
- **Classification:** predict a category.
- **Regression:** predict a number.

| Input | Label | Type |
|---|---|---|
| Email text | spam / not spam | Classification |
| Petal measurements | setosa / versicolor / virginica | Classification (Iris) |
| X-ray image | tumor / no tumor | Classification |
| House size, location, age | $340,000 | Regression |
| Ad spend, season | next month's sales | Regression |

```
size_sqft  bedrooms  age  |  price      <- label
1200       2         10   |  250000
2000       4         3    |  480000
```

**Limitation:** labels are expensive, and wrong labels produce a wrong model.

**Where it shows up:** most production ML, plus the SFT (supervised fine-tuning) step of LLMs (Day 8).

---

## 2. Unsupervised learning: finding structure with no answers

You give the model only inputs, no labels. It discovers patterns on its own.

**Common tasks:**
- **Clustering:** group similar items.
- **Dimensionality reduction:** compress many features into a few, often for visualization.
- **Anomaly detection:** flag items that don't fit.

**Examples:**
- **Customer segmentation:** the model finds groups like "bargain hunters", "big spenders" and "one-time buyers". Nobody told it those groups exist.
- **Fraud and anomaly detection:** learn what normal looks like, flag outliers.
- **Topic discovery:** group 100,000 support tickets into themes.
- **Embeddings (Day 4):** learn that "king" and "queen" are close together, from text alone.

**Limitation:** there is no "right answer" to check against. You judge whether the clusters are useful.

**Where it shows up:** LLM **pretraining** is called **self-supervised**. The model predicts the next word, and the text itself supplies the answer, so no human labels are needed.

---

## 3. Reinforcement learning (RL): learning by trial and error

An **agent** takes **actions** in an **environment** and receives **rewards**. It learns a strategy (a *policy*) that maximizes total reward over time.

```
Agent --action--> Environment
  ^                    |
  +-- reward + state --+
```

**Examples:**
- **Game playing:** AlphaGo played millions of games against itself. Reward: +1 for a win, -1 for a loss.
- **Robotics:** a robot arm learns to grasp objects.
- **Self-driving:** reward for smooth progress, big penalty for collisions.
- **Recommendation feeds:** reward when the user clicks or watches.

**Mini-example, a robot in a maze:**
```
Try move -> hit wall   -> reward -1
Try move -> reach exit -> reward +100
After thousands of attempts, it learns the path that earns the most reward.
```

**What makes it hard:**
- Rewards can be **delayed**, so which move gets the blame?
- The agent must balance **exploration** (try new things) and **exploitation** (use what works).
- Badly designed rewards get gamed. A boat-racing agent once learned to spin in circles collecting bonus points instead of finishing the race.

**Where it shows up:** **RLHF** (Day 9). Humans rate model responses, and RL pushes the LLM toward the responses people prefer.

---

## Choosing the right one

| Situation | Approach |
|---|---|
| "I have examples with known answers" | Supervised |
| "I have lots of data but no labels, and want to explore it" | Unsupervised |
| "There's no dataset, but I can try actions and measure outcomes" | Reinforcement |

**One domain, three approaches: an online store**
- **Supervised:** predict whether a customer will cancel, trained on customers labeled "churned" or "stayed".
- **Unsupervised:** discover customer segments you hadn't defined.
- **Reinforcement:** learn which discount to show each visitor, reward = purchase made.

---

## How this maps to LLMs (a preview)

| LLM stage | Learning type |
|---|---|
| Pretraining (predict next token) | Self-supervised |
| Fine-tuning on example conversations (SFT) | Supervised |
| Alignment with human preferences (RLHF) | Reinforcement |

---

## Quick self-test

1. Training on 50,000 photos labeled "cat" or "dog"
2. Grouping news articles by topic with no categories given
3. A program learning to play Atari by maximizing the game score
4. Predicting tomorrow's temperature from past weather records
5. Finding unusual server logs without anyone having labeled attacks

<details>
<summary>Answers</summary>

1. Supervised (classification)
2. Unsupervised (clustering)
3. Reinforcement
4. Supervised (regression)
5. Unsupervised (anomaly detection)
</details>
