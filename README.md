🧠 Multi‑Agent Research Dashboard
A modular, real‑time research assistant powered by FastAPI, WebSockets, and multi‑agent orchestration.

🚀 Overview
This project is a multi‑agent research system with a clean dashboard UI that lets users submit a question and watch multiple agents collaborate in real time. It’s built to demonstrate:

Agentic AI workflows

Real‑time streaming via WebSockets

Modular backend architecture

A simple, intuitive frontend for visualization

Perfect for showcasing AI engineering, backend development, and agent‑orchestration skills.

✨ Features
Multi‑Agent Pipeline  
Each agent performs a specialized task (search, reasoning, synthesis, etc.).

Real‑Time Timeline Streaming  
The UI displays step‑by‑step agent activity as it happens.

FastAPI Backend  
Clean, modular API with WebSocket support.

Lightweight Frontend  
Simple HTML/JS dashboard for sending questions and viewing results.

Extensible Architecture  
Add new agents, tools, or workflows without breaking the system.

🏗️ Architecture

project/
│
├── api/
│   ├── main.py            # FastAPI app + WebSocket endpoint
│   ├── agents/            # Agent definitions
│   ├── pipelines/         # Multi-agent orchestration logic
│   └── utils/             # Helper functions
│
├── ui/
│   ├── index.html         # Dashboard UI
│   ├── styles.css         # Styling
│   └── app.js             # WebSocket client + UI logic
│
└── requirements.txt

Tech Stack
Python

FastAPI

WebSockets

JavaScript (Vanilla)

HTML/CSS


🧪 How It Works
User enters a research question in the dashboard

The frontend opens a WebSocket connection

The backend orchestrates multiple agents

Each agent sends timeline events back to the UI

The final synthesized answer appears in the “Details” panel
