
# MathMitra — AI-Powered Class 10 Mathematics Tutor

<p align="center">
  <strong>Understand the logic. Fix your mistakes. Master Mathematics.</strong>
</p>

<p align="center">
  An AI-powered mathematics learning assistant designed to help Class 10 students understand problems, analyze their solutions, and improve their mathematical thinking.
</p>

<p align="center">
  <img src="frontend/src/assets/hero.png" alt="MathMitra" width="650"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?logo=react" />
  <img src="https://img.shields.io/badge/TypeScript-Frontend-3178C6?logo=typescript" />
  <img src="https://img.shields.io/badge/AI-Gemini-8E75B2" />
  <img src="https://img.shields.io/badge/Status-Active%20Development-brightgreen" />
</p>

---

## About the Project

MathMitra is an AI-powered mathematics tutor focused on CBSE/NCERT Class 10 Mathematics.

Traditional learning tools often provide only the final answer. MathMitra aims to go further by helping students understand the reasoning behind each step.

Students can submit mathematical work and receive AI-assisted feedback, explanations, and hints to help identify and correct mistakes.

**The goal is simple: help students learn how to solve problems, not just copy answers.**

## Key Features

- **AI-Powered Mathematics Assistance:** Uses Google's Gemini API to support mathematical explanations and feedback.
- **Handwritten Solution Analysis:** Upload mathematical work for AI-assisted analysis.
- **Step-by-Step Verification:** Helps examine mathematical reasoning and identify possible mistakes.
- **Intelligent Hints:** Provides guidance to help students move forward without immediately revealing the entire solution.
- **Mathematical Computation:** Uses SymPy for symbolic mathematics operations.
- **Image Processing:** Uses Pillow for image-related processing.
- **Interactive Learning Interface:** A React-based frontend designed for an accessible learning experience.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI |
| AI Integration | Google Gemini API |
| Symbolic Mathematics | SymPy |
| Image Processing | Pillow |
| API Communication | REST APIs |
| Frontend Deployment | Vercel |
| Backend Deployment | Render |

## Architecture

```text
                 STUDENT
                    |
                    v
          React + TypeScript UI
                    |
                    v
              FastAPI Backend
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Gemini     Math      Image
        AI       Service   Processing
          |         |         |
          +---------+---------+
                    |
                    v
          Feedback and Hints
                    |
                    v
              STUDENT
```

## Project Structure

```text
class-10-maths-tutor-rag-mcp/
│
├── backend/
│   ├── app/
│   │   ├── schemas/
│   │   │   ├── upload.py
│   │   │   └── verification.py
│   │   │
│   │   ├── services/
│   │   │   ├── gemini_service.py
│   │   │   ├── hint_service.py
│   │   │   ├── image_service.py
│   │   │   └── math_service.py
│   │   │
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.tsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.tsx
│   │
│   ├── package.json
│   └── vite.config.ts
│
├── .gitignore
└── README.md
```

## Getting Started

Follow these steps to run MathMitra locally.

### Prerequisites

Install the following:

- Python 3.10 or later
- Node.js and npm
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/thenandiniar/class-10-maths-tutor-rag-mcp.git
cd class-10-maths-tutor-rag-mcp
```

### 2. Set Up the Backend

```bash
cd backend

python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your environment variables using `.env.example`. Add your Gemini API key using the variable name specified in that file.

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend API:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 3. Set Up the Frontend

Open another terminal:

```bash
cd frontend

npm install
npm run dev
```

Open the local URL printed by Vite in your terminal.

## Environment Variables

Keep API keys and other secrets out of source control.

Refer to:

```text
backend/.env.example
```

Configure the required environment variables locally before starting the backend.

**Never commit your actual `.env` file or API keys to GitHub.**

## Deployment

The application is structured for separate frontend and backend deployments.

| Component | Platform |
|---|---|
| Frontend | Vercel |
| Backend | Render |

Configure the frontend API base URL to point to your deployed backend. Configure backend secrets through the deployment platform's environment-variable settings.

## Roadmap

MathMitra is being developed towards a more comprehensive mathematics learning platform.

- [x] React-based learning interface
- [x] FastAPI backend
- [x] Gemini API integration
- [x] Mathematical service layer
- [x] Hint generation service
- [x] Image processing service
- [ ] Reliable NCERT Class 10 question-solving pipeline
- [ ] Chapter-wise NCERT knowledge base
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Model Context Protocol (MCP) integration
- [ ] More robust mathematical answer verification
- [ ] Student learning progress tracking
- [ ] Daily learning streaks
- [ ] LeetCode-inspired mathematics practice system

*Roadmap items are planned features, not claims that they are already implemented.*

## Project Vision

MathMitra aims to make mathematics more approachable, interactive, and understandable.

Instead of simply giving students answers, the platform is being designed to help them:

1. Understand the question.
2. Develop a solution strategy.
3. Work through the mathematical steps.
4. Identify mistakes.
5. Learn from hints and explanations.
6. Build consistent problem-solving habits.

## Contributing

Contributions, suggestions, and ideas are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.

## Author

**Nandini A R**

- GitHub: [@thenandiniar](https://github.com/thenandiniar)
- LinkedIn: [thenandiniar](https://linkedin.com/in/thenandiniar)

## License

This project is currently under development. A license will be added when one is selected.
