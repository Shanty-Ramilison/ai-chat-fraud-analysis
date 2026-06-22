# Fraud Detection AI Assistant

Assistant IA conversationnel permettant d'interroger en langage naturel 
un dataset de détection de fraude bancaire (284 807 transactions).

## Fonctionnalités
- Chat en langage naturel sur des données réelles
- Réponses contextualisées basées uniquement sur le dataset fourni
- Interface web React + backend API Python

## Stack technique
- **Backend**: Python, FastAPI, Groq API (Llama 3.3)
- **Frontend**: React, Tailwind CSS
- **Data**: Pandas (traitement du dataset)

## Le dataset
Credit Card Fraud Detection (Kaggle) — 284 807 transactions, 
0.17% de fraudes, données anonymisées via PCA.

## Installation

### Backend
\```bash
cd projet
pip install -r requirements.txt
uvicorn main:app --reload
\```

### Frontend
\```bash
cd frontend
npm install
npm run dev
\```

## Améliorations futures
- RAG avec base vectorielle (ChromaDB) pour gérer plus de documents
- Authentification utilisateur
- Historique des conversations persistant