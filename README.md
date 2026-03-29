# 🚀 GitHub Cloud Connector (FastAPI)

A simple backend service built with **FastAPI** that integrates with GitHub APIs to perform common actions like fetching repositories and managing issues.

## 🔐 Authentication

This project uses **GitHub Personal Access Token (PAT)** for authentication.

### How it works:

- The token is stored securely in environment variables (`.env`)
- It is passed in the request headers when calling GitHub APIs

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd folder
```

---

### 2. Install dependencies

```bash
uv sync
```

---

### 3. Create `.env` file

```env
GITHUB_TOKEN=your_personal_access_token_here
```

---

### 4. Run the server

```bash
uvicorn main:app --reload
```

---

### 5. Open API Docs

```text
http://localhost:8000/docs
```

---