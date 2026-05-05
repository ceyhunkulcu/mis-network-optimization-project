# Cybersecurity Attack-Path Analysis
### MIS Network Optimization Project — Dijkstra's Shortest Path Algorithm

---

## 📌 Project Description

This project models a corporate network as a **weighted directed graph** and applies **Dijkstra's Algorithm** to identify the most vulnerable attack path an adversary could exploit to reach the organization's main database from an external entry point.

In cybersecurity terms, "shortest path" does not mean physically shortest — it means the path with the **lowest total resistance (difficulty)** for an attacker. By identifying this path, a security team can prioritize hardening the weakest links in their network.

---

## 🗂️ Repository Structure

```
project/
│
├── data/
│   └── network_data.csv          # Input: network topology and edge weights
│
├── src/
│   └── solution.py               # Main Python script (graph model + Dijkstra)
│
├── results/
│   ├── solution_output.txt       # Text report: critical path and total score
│   └── network_visualization.png # Graph image with attack path highlighted
│
├── references/
│   └── references.md             # Academic and technical references
│
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

---

## 🏗️ Network Topology (Nodes & Edges)

### Nodes (Network Assets)

| Node | Description |
|---|---|
| `External_Network` | The attacker's origin — the public internet |
| `External_Firewall` | The perimeter defense layer |
| `Web_Server` | Public-facing web application server |
| `Internal_Network` | The internal corporate LAN segment |
| `Employee_Workstation` | A user endpoint device (phishing/malware target) |
| `Database_Server` | The primary target — contains sensitive business data |
| `Backup_Server` | Secondary data storage, often less secured |

---

## 📄 Dataset Description (`data/network_data.csv`)

The CSV file contains **11 directed edges** representing possible attack transitions between nodes.

### Column Definitions

| Column | Type | Description |
|---|---|---|
| `source` | string | The node the attacker moves **from** |
| `target` | string | The node the attacker moves **to** |
| `difficulty_score` | integer | The effort required to exploit this link (see unit below) |

### Unit of Measurement

The `difficulty_score` is a **composite security index on a scale of 1–10**, where:
- **1–3** = Low resistance (e.g., unpatched service, default credentials, no authentication)
- **4–6** = Moderate resistance (e.g., standard firewall rules, basic access controls)
- **7–10** = High resistance (e.g., multi-factor authentication, encrypted channels, IDS/IPS)

A lower score means the attacker finds that link **easier to exploit**.

### Assumptions Behind the Data

1. **Directed edges** — movement is one-way; compromising a web server does not automatically grant reverse access to the external network.
2. **Difficulty scores are estimates** — in a real engagement, these would be derived from a formal vulnerability assessment (e.g., CVSS scores, penetration test findings).
3. **The graph is static** — network state does not change during the simulation.
4. **All nodes are reachable** — no isolated segments exist in this model.
5. **The attacker has no prior inside knowledge** — they must traverse the graph edge by edge.

---

## ⚙️ How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Analysis
```bash
python src/solution.py
```

### 3. View Outputs
- **Text report:** `results/solution_output.txt`
- **Graph image:** `results/network_visualization.png`

---

## 📊 Expected Output

The algorithm finds the path of **least cumulative difficulty** from `External_Network` to `Database_Server`:

```
Critical Attack Path:
External_Network → Web_Server → Employee_Workstation → Database_Server

Total Difficulty Score: 12
```

This result means the most exploitable attack route bypasses the heavily defended `External_Firewall` (difficulty 8), instead targeting the more vulnerable `Web_Server` (difficulty 3), then pivoting through a compromised employee endpoint to reach the database.

---

## 🔐 Security Implications

The analysis reveals that the **Employee Workstation** is a critical weak link in the network. Organizations should consider:
- Stronger endpoint protection and user awareness training
- Network segmentation to limit lateral movement from workstations to database servers
- Monitoring for anomalous traffic between internal nodes

---

## 📚 References

See [`references/references.md`](references/references.md)
