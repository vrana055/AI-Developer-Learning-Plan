# Day 1 Diagrams

Visual summary of everything covered so far. These are Mermaid diagrams. They render on GitHub and in VS Code with the "Markdown Preview Mermaid Support" extension (the built-in preview does not render Mermaid).

---

## 1. How AI, ML, DL and GenAI nest

```mermaid
flowchart TB
    subgraph AI["AI: any system that seems intelligent (rules, search, learning)"]
        subgraph ML["ML: learns patterns from data"]
            subgraph DL["DL: deep neural networks"]
                GEN["GenAI: generates new content<br/>LLMs, image, audio, video models"]
            end
        end
    end
```

| Layer | Example |
|---|---|
| AI only | Rule-based chess engine, expert system |
| ML | Spam filter, Iris KNN, decision tree for churn |
| DL | Cat-in-photo detector, speech recognition |
| GenAI | Claude, GPT, Midjourney |

---

## 2. Traditional programming vs machine learning

```mermaid
flowchart LR
    subgraph T["Traditional programming"]
        R1["Rules<br/>(you write)"] --> P1(("Program"))
        D1["Data"] --> P1
        P1 --> A1["Answers"]
    end
    subgraph M["Machine learning"]
        D2["Data"] --> L(("Learning<br/>algorithm"))
        A2["Answers<br/>(labels)"] --> L
        L --> R2["Rules<br/>(the model)"]
    end
```

The inputs and outputs swap places. In ML you supply the answers and get the rules back.

---

## 3. Is it Not AI, AI-only, or ML?

```mermaid
flowchart TD
    Q1{"Does the task need<br/>judgment or intelligence<br/>from a human?"}
    Q1 -- No --> N["Not AI<br/>calculator, sort, checkout total"]
    Q1 -- Yes --> Q2{"Did the system learn<br/>its rules from data?"}
    Q2 -- No --> AO["AI-only (rule-based)<br/>chess engine, expert system,<br/>Roomba, game NPC"]
    Q2 -- Yes --> Q3{"Deep neural network?"}
    Q3 -- No --> ML["ML<br/>decision tree, KNN, regression"]
    Q3 -- Yes --> Q4{"Generates new content?"}
    Q4 -- No --> DL["DL (discriminative)<br/>X-ray tumor detector, MNIST"]
    Q4 -- Yes --> GE["GenAI<br/>Claude writing SQL"]
```

---

## 4. Classic ML vs deep learning

```mermaid
flowchart LR
    subgraph C["Classic ML"]
        I1["Raw image"] --> F1["Hand-built features<br/>(you engineer them)"] --> M1["Model"] --> O1["cat / dog"]
    end
    subgraph D["Deep learning"]
        I2["Raw pixels"] --> L1["Layer 1<br/>edges"] --> L2["Layer 2<br/>textures"] --> L3["Layer 3<br/>eyes, ears"] --> L4["Layer 4<br/>cat face"] --> O2["cat 97%"]
    end
```

DL learns the features itself, which is why it wins on images, audio and text.

---

## 5. Discriminative vs generative

```mermaid
flowchart LR
    subgraph DISC["Discriminative: input to label"]
        A1["Email text"] --> B1["Model"] --> C1["spam / not spam"]
    end
    subgraph GENR["Generative: prompt to new content"]
        A2["Prompt:<br/>'Write an email'"] --> B2["Model"] --> C2["New email text"]
    end
```

---

## 6. The three learning types

```mermaid
flowchart TB
    subgraph SUP["Supervised: learn from labeled answers"]
        S1["Input + correct label"] --> S2["Model"] --> S3["Prediction"]
        S3 -. "compare with label,<br/>adjust" .-> S2
    end
    subgraph UNS["Unsupervised: find structure, no labels"]
        U1["Input only"] --> U2["Model"] --> U3["Clusters, anomalies,<br/>embeddings"]
    end
    subgraph REI["Reinforcement: trial and error"]
        R1["Agent"] -- action --> R2["Environment"]
        R2 -- "reward + new state" --> R1
    end
```

---

## 7. Which learning type should I use?

```mermaid
flowchart TD
    Q{"What do you have?"}
    Q -- "Examples with known answers" --> SU["Supervised<br/>classification or regression"]
    Q -- "Lots of data, no labels" --> UN["Unsupervised<br/>clustering, anomaly detection"]
    Q -- "No dataset, but can try actions<br/>and measure outcomes" --> RE["Reinforcement"]
    SU --> SE["Spam filter, house prices,<br/>Iris classifier"]
    UN --> UE["Customer segments,<br/>odd server logs"]
    RE --> RX["Game playing, robotics,<br/>RLHF"]
```

---

## 8. Supervised: classification vs regression

```mermaid
flowchart LR
    SUP["Supervised learning"] --> CL["Classification<br/>predict a category"]
    SUP --> RG["Regression<br/>predict a number"]
    CL --> CE["spam or not, species,<br/>tumor or not"]
    RG --> RE["house price,<br/>tomorrow's temperature,<br/>next month's sales"]
```

---

## 9. How the learning types build an LLM (preview of Days 8 and 9)

```mermaid
flowchart LR
    A["Pretraining<br/>predict the next token<br/>(self-supervised)"] --> B["Fine-tuning on example<br/>conversations (SFT)<br/>(supervised)"] --> C["Alignment with human<br/>preferences (RLHF)<br/>(reinforcement)"] --> D["Assistant like<br/>Claude or ChatGPT"]
```

---

## 10. How an LLM generates text (preview of Days 6 and 7)

```mermaid
flowchart LR
    P["'The capital of France is'"] --> M["LLM predicts<br/>next-token probabilities"]
    M --> T["' Paris' 92%<br/>' Lyon' 2%<br/>' the' 1%"]
    T --> S["Pick one token"]
    S --> N["Append to the text"]
    N --> M
```

---

## 11. The ML workflow you run in the Iris build

```mermaid
flowchart TD
    D["Dataset: 150 flowers<br/>with species labels"] --> SP{"Split"}
    SP --> TR["Train set 80%"]
    SP --> TE["Test set 20%<br/>(never seen in training)"]
    TR --> FIT["model.fit"]
    FIT --> MO["Trained model"]
    MO --> P1["Predict on train set"]
    MO --> P2["Predict on test set"]
    TR --> P1
    TE --> P2
    P1 --> AC1["Train accuracy"]
    P2 --> AC2["Test accuracy + confusion matrix"]
    AC1 --> CMP{"Compare"}
    AC2 --> CMP
    CMP -- "both high" --> OK["Generalizes well"]
    CMP -- "train high, test low" --> OF["Overfitting"]
```

---

## One-page cheat sheet

```
AI  >  ML  >  DL  >  GenAI              (each is a subset of the previous)

Rules you write         ->  traditional code / AI-only
Rules learned from data ->  ML

Supervised     = labels          -> predict (classify or regress)
Unsupervised   = no labels       -> discover structure
Reinforcement  = rewards         -> learn actions

LLM = self-supervised pretraining + supervised SFT + RLHF
```
