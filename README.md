<div align="center">

# Customer Service Ticket Buffer

**An interactive Data Structures & Algorithms project that compares three queue implementations — Shifting Array, Circular Array and Linked Queue — through live visualizations, automated test cases and real-time benchmarking.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Frontend](https://img.shields.io/badge/frontend-HTML%20%7C%20CSS%20%7C%20JS-E34F26?logo=html5&logoColor=white)
![Deploy](https://img.shields.io/badge/deploy-Vercel-000000?logo=vercel&logoColor=white)
![Tests](https://img.shields.io/badge/test%20cases-12%20%C3%97%203%20passing-success)
![Case Study](https://img.shields.io/badge/Case%20Study-12-087F83)


## 🚀 About the Project

<img align="right" width="48%" src="https://github.com/user-attachments/assets/9457a146-6540-4407-a41a-bc082635f620" alt="Customer Service Ticket Buffer Dashboard">

### Real-Time Customer Service Queue Management System

**Manage customer requests. Organize multiple queues. Analyze processing performance.**

Customer Service Ticket Buffer is a real-time queue management system designed to organize, process, and manage customer service requests efficiently.

The project focuses on handling multiple customer queues through structured buffering and queue management. It provides a centralized dashboard to monitor ticket activity, track queue statistics, control processing operations, and analyze system performance.

By combining interactive queue controls, real-time statistics, processing history, and performance analytics, the system provides a comprehensive environment for understanding and managing customer service queues.

<br clear="right"/>

---

## ⚡ Smart Queue Management & Performance Analysis

### Built for Efficient Ticket Processing

**Organize multiple queues. Track operations. Understand performance.**

The system focuses on efficient ticket processing through multiple queue structures and interactive management controls.

Key capabilities include:
<br/>
**Multiple Queues:** Manage customer tickets across three queues.<br/>
**Live Statistics:** Monitor queue activity and processing information.<br/>
**Queue Controls:** Interact with and manage queue operations.<br/>
**Performance Testing:** Execute tests and compare queue performance.<br/>
**History Tracking:** Review previous ticket processing activity.<br/>
**Complexity Analysis:** Understand the performance of queue operations.<br/>
**Benchmark Visualization:** Compare results through interactive charts and recommendations.<br/>

The dashboard brings these capabilities together in one interface, providing a clear overview of queue operations and system performance.

</div>

---

## 📑 Table of Contents

<div align="center">

| | | | |
|:---:|:---:|:---:|:---:|
| [Overview](#-overview) | [Problem Statement](#-problem-statement) | [Features](#-features) | [Screenshots](#-screenshots) |
| [Queue Implementations](#-queue-implementations) | [Benchmark Results](#-benchmark-results) | [Architecture](#-architecture) | [Project Structure](#-project-structure) |
| [Getting Started](#-getting-started) | [Usage Guide](#-usage-guide) | [API Reference](#-api-reference) | [Testing](#-testing) |
| [Deployment](#-deployment-vercel) | [Design Assumptions](#-design-assumptions) | [Tech Stack](#-tech-stack) | [Roadmap](#-roadmap) |
| [Contributing](#-contributing) | [Credits](#-credits) | [License](#-license) |  -  |

</div>

---

## 🔎 Overview

A customer-support desk receives tickets faster than agents can serve them, so tickets are held in a **fixed-size buffer** and served in **first-in, first-out (FIFO)** order. The data structure used for that buffer directly affects performance.

This project implements the same buffer three different ways, runs identical operations on all of them side by side, and shows — visually and with measured numbers — why one is dramatically better than the others.

> **Key finding:** At 4,000 tickets, the Circular Array Queue serves the whole buffer roughly **900× faster** than the Shifting Array Queue, with **~2,000× fewer element moves**.

---

## 📋 Problem Statement

The original case study brief is included in the app (click the **ⓘ** button) and in the repo:

<details>
<summary><b>Click to view the Case Study 12 problem statement</b></summary>
<br>
<img src="https://github.com/Yashhh710/customer-service-ticket-buffer/blob/main/case-study.png?raw=true" alt="Case Study 12 problem statement" width="100%">
</details>

---

## ✨ Features

| | Feature | Description |
|---|---|---|
| 🧱 | **Three queue implementations** | Shifting array, circular array and linked queue, all with identical behavior and overflow/underflow rules |
| 👀 | **Live side-by-side visualization** | Every enqueue/dequeue is applied to all three queues at once; array slots, circular wraparound and linked nodes are drawn in real time |
| 📊 | **Operation counters** | Tracks capacity, tickets waiting, tickets served, total operations, overflows and underflows |
| ✅ | **12 automated test cases** | Edge cases (overflow, underflow, wraparound, capacity 1, invalid capacity) run against all three queues with PASS/FAIL results |
| ⏱️ | **Real-time benchmark** | Fill-then-drain benchmark at n = 500 / 1,000 / 2,000 / 4,000, reporting time (ms) and element moves |
| 📈 | **Log / Linear chart toggle** | Performance bars can switch scale so the small values stay visible |
| 🏆 | **Recommendation engine** | Computes the speed-up factor from live benchmark data and recommends the best structure |
| 🌗 | **Light / dark theme** | Preference persisted in `localStorage` |
| 🔊 | **Sound effects** | Click, typing and completion sounds with a mute toggle |
| 🎬 | **Animated build intro** | A "10 agents build the website" intro that can be skipped or replayed |
| 📱 | **Responsive layout** | Works on desktop and mobile |
| 🪶 | **Zero dependencies** | Pure Python standard library backend, single-file frontend |

---

## 🖼️ Screenshots

| Dashboard - Light Mode | Dashboard - Dark Mode |
|:---:|:---:|
| <img src="https://github.com/user-attachments/assets/247e5ba6-b01a-4e87-a26c-7d5cbba34936" width="100%" alt="Dashboard"> | <img src="https://github.com/user-attachments/assets/b22167dd-c50f-4f90-a721-34b1b1731b7e" width="100%" alt="Dark Mode"> |
| **Agents Build the Site – Demo 1** | **Agents Build the Site – Demo 2** |
| <img src="models/other/demo-1.gif" width="100%" alt="Agents Building Demo 1"> | <img src="models/other/demo-2.gif" width="100%" alt="Agents Building Demo 2"> |

---

## 🧠 Queue Implementations

All three queues share the same interface and rules (see [Design Assumptions](#-design-assumptions)).

<table>
<tr>
<td width="50%" valign="top">

### A. Shifting Array Queue

The front is always index `0`. Dequeue removes `items[0]` and shifts **every** remaining element one slot left.

| Operation | Complexity |
|:---|:---:|
| Enqueue | `O(1)` |
| Dequeue | **`O(n)`** ← bottleneck |

</td>
<td width="50%" valign="top">

### B. Circular Array Queue ⭐ *Recommended*

Stores a `front` index and a `size`. The rear position is computed as `(front + size) % capacity`, so indices **wrap around** and nothing is ever shifted.

| Operation | Complexity |
|:---|:---:|
| Enqueue | `O(1)` |
| Dequeue | `O(1)` |

</td>
</tr>
<tr>
<td width="50%" valign="top">

### C. Linked Queue

A singly linked list with `head` and `tail` pointers. Capacity is still enforced to imitate a fixed buffer.

| Operation | Complexity |
|:---|:---:|
| Enqueue | `O(1)` |
| Dequeue | `O(1)` |

</td>
<td width="50%" valign="top">

### Queue Design

All implementations follow the same FIFO (First In, First Out) principle and fixed-capacity rules.

The implementations allow a direct comparison of different approaches to managing customer tickets.

</td>
</tr>
</table>

## 📊 Queue Comparison

<div align="center">

| Property | Shifting Array | Circular Array | Linked Queue |
|:---|:---:|:---:|:---:|
| Enqueue | `O(1)` | `O(1)` | `O(1)` |
| Dequeue | **`O(n)`** | `O(1)` | `O(1)` |
| Memory | Fixed | Fixed | Grows with nodes (+ pointer per node) |
| Cache locality | Good | Good | Poor |
| Implementation difficulty | Easy | Medium | Medium |
| **Best for a fixed buffer** | ❌ | ✅ | ⚠️ |

</div>

**⭐ Why Circular Wins:**

It has the same O(1) speed as the linked queue, but uses one contiguous fixed-size array with no per-node pointer or allocation overhead — a natural fit for a fixed-capacity ticket buffer.

---

## 📊 Benchmark Results

The benchmark fills a queue with `n` tickets, resets the move counter, then dequeues all `n` tickets, recording wall-clock time and the number of element moves.

**Sample run** (times vary by machine; **move counts are deterministic**):

<div align="center">

| n (tickets) | Shifting (ms) | Circular (ms) | Linked (ms) | Shifting moves | Circular moves | Linked moves |
|---:|---:|---:|---:|---:|---:|---:|
| 500 | 13.672 | 0.074 | 0.064 | 125,250 | 500 | 500 |
| 1,000 | 25.625 | 0.147 | 0.126 | 500,500 | 1,000 | 1,000 |
| 2,000 | 107.664 | 0.327 | 0.264 | 2,001,000 | 2,000 | 2,000 |
| 4,000 | 459.966 | 0.617 | 0.507 | 8,002,000 | 4,000 | 4,000 |

</div>

The shifting queue's moves follow `n(n+1)/2 + n`, i.e. **quadratic growth**, while the other two grow **linearly**.
---

## 🏗️ Architecture

```mermaid
flowchart LR
    subgraph Browser
        UI["index.html<br/>UI + visualizations"]
    end

    subgraph Python["Python backend (stdlib only)"]
        APP["app.py<br/>local HTTP server"]
        API["api/*.py<br/>Vercel serverless functions"]
        TB["tests_and_bench.py<br/>tests · benchmark · demo"]
        Q["queues.py<br/>ShiftingQueue · CircularQueue · LinkedQueue"]
    end

    UI -- "GET /api/tests" --> APP
    UI -- "GET /api/benchmark" --> APP
    UI -- "POST /api/demo" --> APP
    UI -. "production" .-> API
    APP --> TB
    API --> TB
    TB --> Q
```

The same core logic (`queues.py`, `tests_and_bench.py`) is reused by both the **local server** (`app.py`) and the **Vercel serverless functions** (`api/`), so behavior is identical locally and in production.

---

## 📁 Project Structure

```
customer-service-ticket-buffer/
├── app.py                  # Local standard-library HTTP server (python app.py)
├── queues.py               # The three queue implementations
├── tests_and_bench.py      # Test cases, benchmark and demo runner
├── vercel_helpers.py       # Shared JSON helper for serverless functions
├── vercel.json             # Vercel configuration
├── requirements.txt        # (empty — standard library only)
├── index.html              # Single-file frontend (UI, CSS, JS)
├── case-study.png          # Problem statement image
├── api/                    # Vercel serverless endpoints
│   ├── demo.py             #   POST /api/demo
│   ├── tests.py            #   GET  /api/tests
│   └── benchmark.py        #   GET  /api/benchmark
├── public/                 # Static assets served on Vercel
│   ├── index.html
│   ├── case-study.png
│   └── models/             # Sound effects (mouse / keyboard / other)
├── models/                 # Sound effects used by the local server
└── docs/
    └── screenshots/        # README images
```

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.9+** (uses `Path.is_relative_to`). No `pip install` needed.
- Any modern browser.

### Run locally

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/customer-service-ticket-buffer.git
cd customer-service-ticket-buffer

# 2. Start the server
python app.py

# 3. Open the app
#    http://localhost:8000
```

> On some systems use `python3` instead of `python`.

### Run the tests and benchmark in the terminal

```bash
python tests_and_bench.py
```

---

## 🕹️ Usage Guide

1. **Open the app** and click the intro gate to watch the animated build — or press **Skip intro**.
2. **Set the buffer size** (1–12) and click **Reset Buffer**.
3. **Type a ticket name** and click **Add Ticket** to enqueue it into all three queues simultaneously.
4. Click **Serve Next Ticket** to dequeue the oldest ticket from all three.
5. Watch how each structure reacts:
   - **Shifting array** — every waiting ticket slides one slot left (see the *Shift count*).
   - **Circular array** — the rear wraps around to slot 0 once it passes the end.
   - **Linked queue** — only the head pointer moves.
6. Fill the buffer and add one more ticket to trigger an **overflow** (rejected); serve from an empty buffer to trigger an **underflow**.
7. Review **Test Cases**, **Operation History**, **Complexity**, **Performance** and the **Recommended Algorithm** panels below.
8. Use the top-right controls to toggle **sound**, **replay the intro**, switch **theme**, or open the **case study**.

---

## 🔌 API Reference

### `GET /api/tests`
Runs all 12 test cases against every queue.

```json
[
  {
    "name": "Basic FIFO order",
    "capacity": 3,
    "ops": "e:A e:B d d",
    "expected": "[True, True, 'A', 'B']",
    "results": {
      "shifting": { "got": "[True, True, 'A', 'B']", "pass": true },
      "circular": { "got": "[True, True, 'A', 'B']", "pass": true },
      "linked":   { "got": "[True, True, 'A', 'B']", "pass": true }
    }
  }
]
```

### `GET /api/benchmark`
Runs the fill-and-drain benchmark for n = 500, 1000, 2000, 4000.

```json
[
  {
    "n": 500,
    "shifting": { "ms": 13.672, "moves": 125250 },
    "circular": { "ms": 0.074,  "moves": 500 },
    "linked":   { "ms": 0.064,  "moves": 500 }
  }
]
```

### `POST /api/demo`
Applies a list of operations to all three queues and returns their state.

**Request**
```json
{ "capacity": 3, "ops": ["e:A", "e:B", "e:C", "d", "e:D"] }
```
`"e:<name>"` = enqueue, `"d"` = dequeue.

**Response (abridged)**
```json
{
  "circular": {
    "name": "Circular array",
    "view": ["D", "B", "C"],
    "size": 3,
    "moves": 5,
    "last": true,
    "front": 1
  }
}
```

**Errors** return HTTP `400` with `{ "error": "<message>" }` (e.g. invalid capacity).

---

## 🧪 Testing

<div align="center">

Twelve hand-verified test cases run against **all three** implementations (**36 checks total**):

| # | Test | Capacity |
|:---:|:---|:---:|
| 1 | Basic FIFO order | 3 |
| 2 | Underflow on empty queue | 2 |
| 3 | Overflow on full queue | 2 |
| 4 | Capacity one | 1 |
| 5 | Wraparound | 3 |
| 6 | Repeated enqueue/dequeue | 2 |
| 7 | Fill, empty, reuse | 2 |
| 8 | Dequeue after emptied | 1 |
| 9 | Overflow keeps data safe | 2 |
| 10 | Interleaved with overflow | 3 |
| 11 | Order kept across two wraps | 2 |
| 12 | Invalid capacity (0) → `ValueError` | 0 |

</div>
```bash
python tests_and_bench.py
```

Results are also displayed live in the **Test Cases** panel of the dashboard.

---

## ☁️ Deployment (Vercel)

The repo is Vercel-ready: static files are served from `public/` and the Python functions in `api/` become serverless endpoints.

```bash
npm i -g vercel
vercel          # preview deployment
vercel --prod   # production deployment
```

Or import the GitHub repository in the [Vercel dashboard](https://vercel.com/new) — no build settings are required.

> **Note:** Keep `public/index.html` in sync with the root `index.html` when you edit the UI.

---

## 📐 Design Assumptions

Shared by all three implementations:

- **Overflow** — `enqueue` on a full queue returns `False` and leaves the queue unchanged.
- **Underflow** — `dequeue` on an empty queue returns `None`.
- **Capacity** — must be at least `1`, otherwise a `ValueError` is raised.
- **`moves`** — counts element copies / pointer updates, used as a hardware-independent measure of operation cost.
- **Circular queue** — tracks `size` explicitly, so *full* and *empty* are never ambiguous (no wasted slot).

---

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology |
|:---:|:---:|
| Language | Python 3 (standard library only) |
| Backend | `http.server` (`ThreadingHTTPServer`) / Vercel Python Serverless Functions |
| Frontend | HTML5, CSS3, vanilla JavaScript (single file) |
| Hosting | Vercel |
| Audio | MP3 sound effects with HTTP Range support (Safari compatible) |

</div>

---

## 🗺️ Roadmap

- [ ] Add a Priority Queue / Deque variant
- [ ] Configurable benchmark sizes from the UI
- [ ] Export benchmark results as CSV
- [ ] Step-by-step "explain this operation" mode
- [ ] Unit tests with `unittest` / `pytest` and CI via GitHub Actions
- [ ] Dockerfile

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m "Add amazing feature"`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 🙌 Credits

- Click and typing sound effects from royalty-free creators (Dragon Studio, Universfield, SoundReality, Matthew Vakaliuk, NCPrime) — please verify their licenses before redistribution.
- Developed as **Case Study 12 — Queue Implementations** for a Data Structures & Algorithms course.

---

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div>
