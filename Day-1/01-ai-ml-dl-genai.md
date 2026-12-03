# AI vs ML vs DL vs GenAI, with examples

## The nesting

```
AI  (any "intelligent" behavior)
 └── ML  (learns from data)
      └── DL  (deep neural networks)
           └── GenAI  (generates new content)
```

Each layer is a subset of the one above it. All GenAI is DL, all DL is ML, and all ML is AI. The reverse is not true.

---

## 1. AI: any system that seems intelligent

The definition says nothing about how it works. Hand-written rules count.

**Example: a rule-based chess engine (early Deep Blue style)**
```
if opponent_queen_threatens_my_king: move_king_or_block()
score = material_count + king_safety + center_control
pick move with best score after searching 10 moves ahead
```
Humans wrote every rule. Nothing was learned from data. It is still AI.

**Other rule-based AI:**
- A phone-menu bot ("press 1 for billing")
- Route planning with A* search
- Game NPCs driven by state machines

### Not AI vs AI-only (rule-based)

Both are hand-written code with no learning. The difference is **what the task is**, not how the code is written.

> If a human would need intelligence to do the task, a rule-based system doing it counts as AI. If the task is just mechanical computation, it doesn't.

**Not AI (mechanical tasks):** calculator, sorting a list, checkout total, password length check.

```python
def total(price, qty, tax_rate):
    return price * qty * (1 + tax_rate)
```

**AI-only (judgment tasks done with rules):** chess engine, medical expert system (MYCIN style), A* route planning, a game guard that patrols and chases you, a Roomba navigating with fixed rules.

```python
if fever and cough and chest_pain:
    diagnosis = "possible pneumonia"
if diagnosis == "possible pneumonia" and no_penicillin_allergy:
    recommend("antibiotic X")
```

| Task | Classification | Why |
|---|---|---|
| Add up a shopping cart | Not AI | Pure arithmetic |
| Sort names alphabetically | Not AI | Exact fixed procedure |
| Check a password is 8+ chars | Not AI | Simple validation |
| Chess engine with scoring rules | AI-only | Playing chess takes intelligence |
| Rule-based symptom checker | AI-only | Diagnosis takes judgment |
| Game guard that chases you | AI-only | Simulates decision-making |

The line is blurry. `if temp < 18: heat_on()` is usually **not AI**, but a chatbot with 200 `if/else` rules answering customer questions is **AI-only**. There is no official boundary, and the "AI effect" joke applies: once a computer can do something, we stop calling it AI.

---

## 2. ML: the system learns the rules from data

**The key shift:** you don't write the rules. You give examples, and the algorithm finds the rules.

| | Traditional programming | Machine learning |
|---|---|---|
| You provide | Rules + data | Data + answers |
| You get | Answers | Rules (a "model") |

**Example: spam filter**

*Traditional:*
```python
if "free money" in email or "click here" in email:
    return "spam"
```
Spammers write "fr33 m0ney" and it breaks. You keep adding rules forever.

*ML:*
```python
# 10,000 emails, each labeled spam / not spam
model.fit(emails, labels)
model.predict(new_email)  # -> "spam" (92% confident)
```
The model finds patterns you would never have written down: odd sender domains, link-to-text ratio, time of day.

**Other ML examples:**
- Predicting house prices from size, location and age
- Netflix recommending shows based on what similar users watched
- Fraud detection on credit card transactions
- The Day 1 Iris classifier

**ML is not always deep learning.** KNN on Iris is classic ML. There is no neural network.

---

## 3. DL: ML using deep neural networks

Deep learning is ML that uses neural networks with many layers. Classic ML needs you to hand-pick features. DL learns the features itself.

**Example: recognizing a cat in a photo**

*Classic ML:* engineer features by hand (edge counts, color histograms, ear shapes). Hard and brittle.

*DL:* feed in raw pixels. The layers learn a hierarchy:
```
Layer 1: edges and lines
Layer 2: corners, textures
Layer 3: eyes, ears, fur patterns
Layer 4: "cat face"
Output:  cat (97%)
```

**Other DL examples:** face unlock, speech recognition (Whisper), Google Translate, camera-based driving perception, MNIST digit recognition (Day 3).

**Rule of thumb:**
- Small, tabular data (spreadsheets): classic ML often wins
- Images, audio, text, huge data: DL wins

---

## 4. GenAI: DL that creates new content

Most DL models are **discriminative**: they classify or predict. **Generative** models produce new things that look like their training data.

| Discriminative DL | Generative DL (GenAI) |
|---|---|
| "Is this email spam?" -> label | "Write me an email" -> new text |
| "What's in this photo?" -> "cat" | "Draw a cat on a skateboard" -> new image |
| "What digit is this?" -> 7 | "Write code for a login form" -> new code |

**Examples by type:**
- Text/code: Claude, GPT, Gemini, GitHub Copilot
- Images: Midjourney, DALL-E, Stable Diffusion
- Audio: ElevenLabs, Suno
- Video: Sora, Veo

**How LLMs generate (preview of Days 6 to 7):** they are trained to predict the next token. Given "The capital of France is", the model assigns high probability to " Paris". Repeat one token at a time and you get paragraphs.

---

## One task at each level

Task: **"Handle customer support emails"**

| Level | Approach |
|---|---|
| **AI (rules)** | `if "refund" in email: send refund_template`. Works until someone writes "I want my money back". |
| **ML** | Train a classifier on 5,000 labeled emails (refund, shipping, bug, other) to route them. |
| **DL** | A neural network reads the raw text and understands phrasing and context better than ML with hand-built features. |
| **GenAI** | An LLM reads the email, understands it, and writes a personalized reply. |

---

## Common confusions

- **"ChatGPT is AI, so AI = ChatGPT."** No. ChatGPT is GenAI, one small corner of AI.
- **"ML and AI are the same."** Rule-based systems are AI but not ML.
- **"Deep learning is just a better ML."** DL needs far more data and compute. Often a simple model is better.
- **"The model understands."** It learned statistical patterns. Treat outputs skeptically (hallucinations come on Day 9).

---

## Quick self-test

Classify each: not AI, AI-only, ML, DL or GenAI. Pick the most specific.

1. A calculator app
2. A Roomba that bounces off walls using fixed rules
3. Predicting customer churn from a spreadsheet with a decision tree
4. Detecting tumors in X-rays with a convolutional network
5. Claude writing a SQL query from your description

<details>
<summary>Answers</summary>

1. Not AI (plain deterministic code)
2. AI-only (rule-based)
3. ML (not deep)
4. DL (discriminative)
5. GenAI
</details>
