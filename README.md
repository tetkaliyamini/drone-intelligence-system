# drone-intelligence-system
An AI-powered Drone Intelligence System for India built using RAG, MCP tools, FastAPI, and Streamlit. The system provides drone regulations, use cases, business insights, intelligent calculators, and an interactive dashboard tailored to India’s drone ecosystem.
# 🚁 Drone Intelligence System for India

An AI-powered Drone Intelligence System built as part of an AI/ML Internship Project.
git commit -m "chore: initial project structure"
git commit -m "feat: implement RAG pipeline with ChromaDB"
git commit -m "feat: add MCP calculation tools"
git commit -m "feat: build FastAPI backend"
git commit -m "feat: add Streamlit frontend"
git commit -m "docs: add README, architecture, and deployment files"
# Drone Intelligence System for India 🇮🇳🚁

An AI-powered Drone Intelligence System built as part of an AI/ML Internship project.
The system provides drone-related knowledge, regulations, business insights,
and intelligent calculation tools tailored for India.

---

## 🚀 Features
- RAG-based AI Chat (Drone rules, use cases, market insights)
- DGCA Compliance Checker
- Drone Flight Time Calculator
- ROI Calculator for drone businesses
- Drone Recommendation Engine
- Interactive Streamlit Dashboard
- FastAPI Backend with Swagger UI

---

## 🏗 Architecture
User → Streamlit Frontend → FastAPI Backend  
→ RAG (ChromaDB + Embeddings)  
→ MCP Tools (Calculators)

---

## 🛠 Tech Stack
- Python
- FastAPI
- Streamlit
- ChromaDB
- HuggingFace Transformers
- SentenceTransformers

---

## ⚙️ Setup Instructions

```bash
git clone <repo-url>
cd drone-intelligence-system
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
