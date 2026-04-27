# 🚀 DPO Training Dataset Builder from PostgreSQL Feedback

## 📌 Overview

This project builds a **DPO (Direct Preference Optimization) dataset** from PostgreSQL feedback data.

It:

* Extracts prompt-response pairs
* Identifies preferred (chosen) vs rejected responses
* Filters by confidence
* Exports dataset in JSONL format

👉 Ready for training LLMs using RLHF / DPO pipelines.

---

## 🧠 How It Works

1. **Feedback Data**

   * Stored in PostgreSQL tables

2. **Preference Pairs**

   * Winner vs loser responses

3. **Filtering**

   * Keep only high-confidence pairs

4. **Dataset Creation**

   * Format as:

     ```json
     { "prompt": "...", "chosen": "...", "rejected": "..." }
     ```

5. **Export**

   * Save as `.jsonl` file

---

## 📂 Project Structure

```bash id="t7p3k9"
dpo-dataset-builder-postgres/
│── main.py        # Entry point
│── db.py          # DB connection
│── builder.py     # Dataset logic
│── schema.sql     # Sample schema
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash id="v3m8x2"
pip install -r requirements.txt
```

---

## 🗄️ Setup PostgreSQL

### Create Database

```sql id="p2x6r1"
CREATE DATABASE dpo_db;
```

### Create Tables

```bash id="k8n4z5"
psql -U postgres -d dpo_db -f schema.sql
```

---

## ▶️ Run Project

```bash id="n1q7w4"
python main.py
```

---

## 🧪 Example Output

```json id="m5c9x8"
{"prompt":"Explain RAG","chosen":"RAG combines retrieval and generation","rejected":"RAG is random guessing"}
```

---

## 🧠 Real Use Case

If you're building:

* ChatGPT-like systems
* AI assistants
* Fine-tuned LLMs

👉 This tool helps:

* Convert feedback into training data
* Improve model responses
* Enable DPO / RLHF pipelines

---

## 🛠️ Tech Stack

* Python
* PostgreSQL
* Psycopg2

---

## 🔥 Future Improvements

* 📊 ELO ranking for better preference scoring
* 🔍 Semantic deduplication
* 🤗 Export to HuggingFace dataset format
* ⚡ Data quality filtering
* 🌐 API for dataset generation

---

## 💡 Key Idea

> Human feedback → Structured pairs → Train better LLMs

---

## 📜 License

MIT License
