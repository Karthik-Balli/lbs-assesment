# The Live Leaderboard System

A high-performance, thread-safe leaderboard system built using **FastAPI + Treap (Randomized Balanced BST)**.

This system maintains a real-time ranking of players with efficient support for:

* Score updates (including negative deltas)
* Top-K queries
* Rank lookups
* Rank range queries
* Concurrent updates
* Large-scale user base (500,000+ players)

---

# 📌 Problem Overview

Firstly we will try to go through the problem statement,

We are given a **stream of score update events**:

```json
{ "user_id": "alice", "delta": 100 }
```

The system must:

* Maintain the leaderboard in real-time
* Support thousands of updates per second
* Return top K players efficiently
* Return rank of any player in O(log n)
* Be thread-safe
* Clamp scores so they never go below 0

As specified in the assessment document:

* `get_rank()` must run in **O(log n)**
* `get_top_k()` must run in **O(k log n)**
* Support **500,000+ players**
* Score updates must be thread-safe 

---

# 🧠 Design Approach

## Why Not Sort Every Time?

Sorting 500k players per query would be:

```
O(n log n)
```

This is too slow for real-time systems.

---

## Selected Architecture

We use:

```
HashMap + Treap + Lock
```

### 1️⃣ HashMap

```python
user_id → score
```

* O(1) score lookup
* Required for updates

---

### 2️⃣ Treap (Randomized Balanced BST)

Treap stores players sorted by:

```
(-score, user_id)
```

Why negative score?

Because we want **higher scores first**.

Tie-breaking rule:

```
If scores equal → alphabetical user_id
```

Treap guarantees (average case):

```
Insert: O(log n)
Delete: O(log n)
Rank: O(log n)
Kth element: O(log n)
```

This satisfies all complexity requirements.

---

### 3️⃣ Thread Safety

We use:

```python
threading.Lock()
```

`update_score()` is protected to ensure safe concurrent updates.

---

# 📂 Project Structure

```
leaderboard-system/
│
├── app/
│   ├── main.py
│   ├── api/
│   │   └── routes.py
│   ├── services/
│   │   └── leaderboard_service.py
│   ├── data_structures/
│   │   └── treap.py
│   ├── models/
│   │   └── treap_node.py
│   └── schemas/
│       └── leaderboard_schema.py
│
└── README.md
```

---

# 🚀 API Endpoints

### Update Score

```
POST /update-score
```

Body:

```json
{
  "user_id": "alice",
  "delta": 100
}
```

---

### Get Top K

```
GET /top-k/{k}
```

Example:

```
GET /top-k/5
```

---

### Get Rank

```
GET /rank/{user_id}
```

---

### Get Players in Rank Range

```
GET /range?start=1&end=10
```

---

# 🔁 Score Update Logic

Score updates follow:

```python
new_score = max(0, old_score + delta)
```

This ensures scores never drop below zero, as required in the assessment 

---

# ⏱ Time Complexity

| Operation            | Complexity |
| -------------------- | ---------- |
| update_score         | O(log n)   |
| get_rank             | O(log n)   |
| get_top_k            | O(k log n) |
| get_players_in_range | O(k log n) |

Where `n` = number of players.

---

# 🏗 Production Scalability Discussion

In a real-world gaming platform, this architecture could evolve into:

```
Game Servers
      ↓
Event Stream (Kafka)
      ↓
Leaderboard Service
      ↓
Redis Sorted Set
      ↓
API Layer
```

Redis Sorted Sets internally use skip lists, providing similar O(log n) performance.

For horizontal scaling:

* Shard by region
* Shard by tournament
* Use distributed caching

---

# 🧪 How To Run

Install dependencies:

```
pip install fastapi uvicorn
```

Run server:

```
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

# 🎯 Key Engineering Decisions

* Chose Treap over AVL/Red-Black for implementation simplicity
* Maintained subtree sizes for efficient rank queries
* Used lock-based concurrency control
* Verified correctness with stress tests
* Designed with production scalability in mind

---

# 📌 Summary

This solution:

* Meets all complexity constraints
* Is thread-safe
* Supports large-scale user base
* Is structured like a production backend
* Includes testing and validation
* Explains scalability considerations

---

Thanks to team ArthaX AI team, I got such a deep understanding in how data-structures make the system so effecient. I'm looking forward to move for the further rounds.
