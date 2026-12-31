# 📦 Supplier Follow-Up Assistant

### AI-Powered Multilingual Supplier Communication

Supplier Follow-Up Assistant is a Python application designed
to streamline supplier communication by generating professional,
AI-powered follow-up emails.

The application helps users request information about purchase
orders, material availability, and expected delivery dates.

Built with Python, Streamlit, LangChain, and OpenAI.

---

## 🎯 Project Overview

Supplier communication is an essential activity in procurement,
material logistics, and supply chain management.

Manually writing follow-up emails can become repetitive,
especially when communicating with international suppliers.

This project explores how Generative AI can simplify
business communication while maintaining clarity,
professionalism, and consistency.

---

## ✨ Features

- 🤖 AI-powered email generation
- 🌍 Multilingual support:
  - English
  - German
  - Portuguese
  - Spanish
- 📦 Purchase order and material references
- 📅 Delivery status and expected delivery date requests
- 🎯 Customizable communication tone
- ✏️ Editable generated emails
- 📋 Easy email copying
- ✅ Input validation

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | Interactive web interface |
| LangChain | LLM integration and prompt management |
| OpenAI GPT-4o-mini | AI-powered text generation |
| Git & GitHub | Version control |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/CharlG/supplier-follow-up-assistant.git
```

### 2. Navigate to the project

```bash
cd supplier-follow-up-assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

---

## 🔐 API Configuration

This application requires an OpenAI API key.

For security reasons, API keys are not included in
the source code.

On Windows, configure the environment variable:

```powershell
setx OPENAI_API_KEY "YOUR_API_KEY"
```

Open a new terminal after setting the variable.

---

## ▶️ Running the Application

Execute:

```bash
streamlit run supplier_assistant.py
```

Streamlit will start the application locally.

---

## 📸 Application Preview

![Supplier Follow-Up Assistant](screenshots/application.png)

---

## 🔮 Future Improvements

- Email export functionality
- Additional customization options
- Improved error handling
- Enhanced user interface
- Deployment for online demonstrations

---

## 🔒 Data Privacy

This project is intended for educational and portfolio
demonstration purposes.

Use fictional supplier information, purchase orders,
and material numbers when testing the application.

Do not enter confidential business information or
sensitive data.

---

## 👨‍💻 Author

**Charlie G**

Data Analytics | Business Intelligence | AI Solutions

---

⭐ Built as part of my journey in AI development,
process automation, and intelligent business solutions.