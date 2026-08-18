# IT System Log Analyzer — Centralized Cross-Location Threat Correlation & Explainable Risk Assessment

> **Designed for Multi-Location Distributed Security Operations (e.g., CRPF, Defence, and Enterprise IT Infrastructure)**

A professional, high-performance cybersecurity prototype demonstrating centralized log collection, log normalization, cryptographic tamper detection, identity linking, **Cross-Location Threat Correlation**, and **Explainable Risk Scoring**.

---

## 🌟 Core Innovations & Highlights

1. **⭐ Cross-Location Threat Correlation (Primary Feature)**:
   - Does not treat security logs in isolation.
   - Analyzes temporal sequences across geographically separated data centers (**North**, **South**, **East**, **West**).
   - Identifies distributed attack chains: credential guessing in one region, unauthorized access in another from an unregistered device, followed by data exfiltration in a third region within a short time window.

2. **🧠 Explainable Context-Based Risk Assessment**:
   - Scores are **never arbitrary numbers**.
   - Computes transparent, deterministic scores (0–100) mapped to **LOW**, **MEDIUM**, **HIGH**, and **VERY HIGH** risk bands.
   - Provides granular factor breakdowns, natural language causal explanations, and actionable SOC remediation steps.

3. **🕸️ Interactive Attack Graph & Forensic Timeline**:
   - Dynamic canvas graph connecting: `User Identity` ➔ `Hardware Devices` ➔ `Regional Gateways` ➔ `Target Servers` ➔ `Classified Resources`.
   - Chronological cross-location attack timeline showing incident evolution.

4. **🔐 Cryptographic Log Integrity & Tamper Detection Lab**:
   - Signs logs with **HMAC-SHA256** digests at edge collection agents.
   - Real-time cryptographic validation detects altered fields (`source_ip`, `login_status`, `raw_log`) immediately.

5. **📡 Local Agent Offline Synchronization**:
   - Edge collectors at North, South, East, and West handle network disconnections by buffering events in local queues.
   - Upon reconnection, events synchronize with the Central Analyzer and trigger automatic threat correlation.

6. **🧠 Supervised Machine Learning Threat Classifier**:
   - Trained on 1,200+ structured, labeled multi-region attack and baseline samples.
   - Provides ML class prediction, confidence levels, and Gini feature importance explainability.

---

## 🏗️ System Architecture & Workflow

```
Distributed Regional Locations (North, South, East, West)
   │
   ▼
Local Agent (Edge Normalization + HMAC-SHA256 Signing + Offline Buffer)
   │
   ▼
Central Ingestion & Offline Sync Queue
   │
   ├──▶ 🔐 Log Integrity & Tamper Detection (HMAC-SHA256 Verification)
   │
   ├──▶ 👤 Identity Linking & Velocity Engine (Impossible Travel Check)
   │
   ├──▶ ⭐ Cross-Location Threat Correlation Engine (Multi-Step Chains)
   │
   ├──▶ 🎯 Explainable Context-Based Risk Scoring (Factor Breakdown)
   │
   ├──▶ 🧠 Supervised ML Threat Classifier (Decision Tree Ensemble)
   │
   └──▶ 🚨 Explainable Alert Generator (Attack Graph + Timeline + Playbook)
         │
         ▼
SOC Security Dashboard (Interactive Operations Console)
```

---

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.9+** (Runs out-of-the-box with **ZERO external pip dependencies** using standard libraries).

### Running the Application

1. **Start the Central Web Server & Dashboard**:
   ```bash
   python3 run.py
   ```
   *Or:*
   ```bash
   python3 backend/server.py
   ```

2. **Access the SOC Dashboard**:
   Open your browser and navigate to:
   ```
   http://127.0.0.1:8000
   ```

3. **Run Automated Test Suite**:
   ```bash
   python3 -m unittest tests/test_analyzer.py
   ```

4. **Train / Retrain Supervised ML Model via CLI**:
   ```bash
   python3 scripts/train_ml.py
   ```

---

## 🎬 Demonstration Walkthrough for Evaluators

### 1. Scenario A — Low Risk (Normal Typo Recovery)
- Click **🟢 Scenario A (Low)** in the top quick-launcher.
- **Behavior**: User `user_u102` logs in at **North (N-01)** with 2 failed password attempts from their known corporate workstation (`DEV-WIN-9021`), followed by a successful login.
- **Score**: `~8/100 (LOW RISK)`
- **Explanation**: Minor password typo from trusted device and normal base location. No intervention needed.

### 2. Scenario B — Medium Risk (Repeated Auth Failures)
- Click **🟡 Scenario B (Med)**.
- **Behavior**: 7 consecutive password failures followed by a successful login from the same workstation at **North**.
- **Score**: `~48/100 (MEDIUM RISK)`
- **Explanation**: Heightened alert due to repeated authentication failures (possible brute-force), but constrained to a single known device.

### 3. Scenario C — High Risk (Unknown Device & Unusual Location)
- Click **🟠 Scenario C (High)**.
- **Behavior**: Multiple failed logins at **North (N-01)**, followed by an immediate successful login at **South (S-01)** using an **unregistered device (`DEV-UNKNOWN-88`)**.
- **Score**: `~73/100 (HIGH RISK)`
- **Explanation**: Credential misuse detected across regions with unregistered hardware.

### 4. Scenario D — Very High Risk (Distributed Multi-Location Attack Chain)
- Click **🔴 Scenario D (Very High)**.
- **Behavior**: 
  - 10:00 AM — **North (N-01)**: 5 failed logins followed by logon.
  - 10:07 AM — **South (S-01)**: Same account accessed from unusual location via unregistered device `DEV-UNKNOWN-88` (Impossible travel velocity: >1200 km/h).
  - 10:12 AM — **East (E-02)**: Lateral movement and bulk classified database exfiltration.
- **Score**: `~90/100 (VERY HIGH RISK)`
- **Attack Graph**: View the interactive visual graph connecting user `user_u102` across North, South, and East servers to the target database.
- **Timeline**: View chronological steps and recommended emergency containment playbook.

### 5. 🔐 Log Tampering Detection Lab
- Navigate to the **Log Tamper Lab** tab.
- Select any event, change `source_ip` to `127.0.0.1` or `login_status` to `SUCCESS`, and click **Execute Unauthorized Alteration**.
- Observe the instant **HMAC-SHA256 signature mismatch** and tamper alert.

### 6. 📡 Local Agent Offline Buffering & Resynchronization
- Navigate to the **Local Agents & Offline Sync** tab.
- Click **Simulate Network Cut** on the **East Agent** (turns `OFFLINE`).
- Click **Generate Local Log** (logs are queued in the local offline buffer).
- Click **Restore Connectivity** ➔ **Synchronize Buffered Logs**.
- Watch the buffer drain, ingest into Central Intelligence, and trigger immediate cross-location threat correlation.

### 7. 🧠 Supervised ML Model Inspector
- Navigate to the **Supervised ML Inspector** tab.
- Inspect the **98.75% Test Accuracy**, **Gini Feature Importances**, and the **4x4 Confusion Matrix**.
- Use the **ML Inference Playground** to test custom telemetry attributes and observe real-time classification.

---

## 📁 Repository Structure

```
.
├── backend/
│   ├── server.py              # Central HTTP REST API & Web Server (Multi-threaded, SQLite backed)
│   ├── models.py              # Data classes & canonical schemas (LogEvent, CorrelatedIncident, etc.)
│   ├── database.py            # SQLite schema, queries, indices, and persistence layer
│   ├── normalizer.py          # Log parser & normalizer for Windows, Linux, Web, and DB logs
│   ├── identity_linker.py     # Identity, session, and impossible-travel velocity engine
│   ├── correlation_engine.py  # ⭐ Cross-Location Threat Correlation, Graph & Timeline builder
│   ├── risk_scorer.py         # 🎯 Explainable context-based risk scoring & recommendation engine
│   ├── ml_engine.py           # 🧠 Supervised ML model (Decision Tree / Random Forest / Metrics)
│   ├── integrity_engine.py    # 🔐 HMAC-SHA256 cryptographic signing and tamper detection
│   ├── agent_simulator.py     # Local Agent manager (connectivity states, offline queues, sync)
│   └── scenarios.py           # Scenario presets (Scenarios A, B, C, D, Tamper, Continuous)
├── data/
│   ├── labeled_threat_dataset.csv  # 1,200+ labeled rows for supervised ML
│   └── log_analyzer.db             # Central SQLite storage
├── frontend/
│   ├── index.html             # Master SOC Dashboard SPA
│   ├── css/
│   │   └── dashboard.css      # Cyber dark SOC theme, glassmorphism, responsive grid
│   └── js/
│       ├── app.js             # State orchestrator, polling loop, scenario manager
│       └── components/
│           ├── geo_map.js     # Multi-region geographic threat map
│           ├── attack_graph.js# Interactive force-directed Attack Graph visualizer
│           ├── timeline.js    # Chronological cross-location attack timeline
│           ├── risk_gauge.js  # Score breakdown cards and explainability gauge
│           ├── log_table.js   # Filterable log explorer with raw payload inspector
│           ├── tamper_lab.js  # Interactive log tampering testbed
│           ├── agent_panel.js # Offline agent buffer and sync simulator
│           └── ml_panel.js    # ML metrics, confusion matrix & inference sandbox
├── scripts/
│   ├── generate_dataset.py    # Dataset generation script with synthetic domain entropy
│   └── train_ml.py            # CLI script to train and evaluate ML model
├── tests/
│   └── test_analyzer.py       # Full unit and integration test suite
├── run.py                     # Root executable launcher
├── README.md                  # System documentation
└── requirements.txt           # Optional dependencies
```

---

## 🛡️ CRPF & Enterprise Operational Impact
- **Eliminates Blind Spots**: Detects slow, distributed attacks that evade single-location perimeter firewalls.
- **Reduces Alert Fatigue**: Aggregates hundreds of isolated log events into high-fidelity, correlated incidents with clear causal explanations.
- **Zero-Dependency Deployment**: Ready to deploy in airgapped, high-security, and edge environments without external cloud dependencies.
