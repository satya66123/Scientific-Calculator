# 🤖 AI Scientific Calculator v2.0

> A professional **AI Scientific Calculator** built using **Python, Streamlit, Ollama, OpenAI, Anthropic, SymPy, and AI Agents**. It enables natural language mathematical problem solving, AI-powered explanations, history management, export functionality, and support for multiple AI providers.

---

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red?logo=streamlit)
![Ollama](https://img.shields.io/badge/Ollama-Supported-success)
![OpenAI](https://img.shields.io/badge/OpenAI-Supported-blue)
![Anthropic](https://img.shields.io/badge/Anthropic-Supported-purple)
![SymPy](https://img.shields.io/badge/SymPy-Latest-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Version](https://img.shields.io/badge/Version-v2.0.0-success)
![Status](https://img.shields.io/badge/Project-Completed-success)
![Python CI](https://github.com/satya66123/Scientific-Calculator/actions/workflows/python-tests.yml/badge.svg)

---

# 📌 Project Overview

AI Scientific Calculator v2.0 is an intelligent mathematical assistant built using **Python**, **Streamlit**, **AI Agents**, and **Multiple AI Providers**.

Unlike a traditional calculator, users can ask mathematical questions in natural language. The AI understands the query, processes it using the selected provider, and generates an accurate response.

The project is designed using a modular architecture consisting of **AI Agents**, **Provider Factory**, **Provider Abstraction**, and **Utility Modules**, making it scalable, maintainable, and easy to extend.

---

# 🚀 Application

## 🤖 app_ai.py

The AI-powered version of the Scientific Calculator.

Run

```bash
streamlit run app_ai.py
```

---

# ✨ Features

## 🤖 AI Calculator

- Natural Language Mathematics
- Scientific Calculations
- Mathematical Reasoning
- AI-powered Responses
- Step-by-step Explanations
- Markdown Output

---

## 🧠 AI Agent

- AI Calculator Agent
- Prompt Engineering
- Provider Abstraction
- Intelligent Prompt Builder
- Mathematical Assistant

---

## 🔄 Multi AI Provider Support

Supports multiple AI providers.

### Ollama

- qwen2.5:1.5b
- gemma2:2b
- phi3:latest
- gemma3:4b
- mistral:latest
- llama3:8b
- llama3.1:8b
- qwen3:8b

### OpenAI

- GPT-5.5 (Configurable)

### Anthropic

- Claude Sonnet (Configurable)

---

## 📚 AI Features

- Natural Language Questions
- AI Explanations
- Mathematical Problem Solving
- Scientific Calculations
- Educational Responses
- Professional Formatting

---

## 📜 History Manager

- Save Questions
- Save Responses
- Provider Information
- Model Information
- Timestamp
- History Statistics
- Clear History

---

## 📤 Export Manager

Supported Formats

- TXT
- PDF
- DOCX
- Markdown

Export Includes

- Question
- Answer
- Provider
- Model
- Timestamp

---

## 🎨 Modern User Interface

- Modern Dashboard
- Professional Sidebar
- Theme Support
- Clean Layout
- Responsive Design
- Professional Header
- Professional Footer
- Loading Spinner

---

## ⚙️ AI Settings

- AI Provider Selection
- AI Model Selection
- Temperature
- Max Tokens
- Provider Information
- Model Information

---

# 📂 Project Structure

```text
Scientific-Calculator/
│
├── agents/
│   ├── ai_calculator_agent.py
│   ├── export_agent.py
│   └── history_agent.py
│
├── providers/
│   ├── base_provider.py
│   ├── provider_factory.py
│   ├── ollama_provider.py
│   ├── openai_provider.py
│   └── anthropic_provider.py
│
├── exports/
├── history/
├── utils/
├── docs/
├── tests/
│
├── app_ai.py
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🏗 Architecture

```
                     User
                       │
                       ▼
                 Streamlit UI
                       │
                       ▼
           AI Scientific Calculator
                       │
                       ▼
            AI Calculator Agent
                       │
                       ▼
              Provider Factory
        ┌──────────┼──────────┐
        ▼          ▼          ▼
    Ollama      OpenAI    Anthropic
        │
        ▼
    Selected AI Model
        │
        ▼
   AI Generated Response
        │
        ▼
 History → Export → Download
```

---

# 🧠 Supported Ollama Models

| Model | Purpose |
|--------|---------|
| qwen2.5:1.5b | Fast Mathematical Reasoning |
| gemma2:2b | General AI |
| phi3:latest | Scientific Reasoning |
| gemma3:4b | Balanced AI |
| mistral:latest | Advanced Responses |
| llama3:8b | High Quality Reasoning |
| llama3.1:8b | Enhanced Mathematical Reasoning |
| qwen3:8b | Default Recommended Model |

---

# 🚀 Installation

Clone Repository

```bash
git clone https://github.com/satya66123/Scientific-Calculator.git
```

Navigate

```bash
cd Scientific-Calculator
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run

```bash
streamlit run app_ai.py
```

---

# 💬 Example Questions

```
What is sqrt(625)?

Differentiate x^3 + 5x

Integrate sin(x)

Solve x² + 5x + 6 = 0

Find determinant of matrix

Explain Bayes Theorem

Calculate EMI for ₹10 lakh at 8%

Convert 25 km to miles
```

---

# 📸 Application Screenshots

## 🤖 AI Dashboard

```
screenshots/ai_dashboard.png
```

---

## 💬 AI Calculator

```
screenshots/ai_calculator.png
```

---

## ⚙ AI Settings

```
screenshots/ai_settings.png
```

---

## 📤 Export

```
screenshots/export.png
```

---

## 📜 History

```
screenshots/history.png
```

---

# 🛠 Technologies Used

- Python
- Streamlit
- Ollama
- OpenAI
- Anthropic
- SymPy
- Requests
- python-docx
- ReportLab
- Markdown
- unittest

---

# 📚 Documentation

Documentation includes

- Introduction
- AI Architecture
- Provider Factory
- AI Agent
- Prompt Engineering
- Installation
- Export Guide
- History Guide
- User Guide
- Developer Guide
- Changelog
- Contributing Guide

---

# 📈 Version Timeline

## Version 2.0

- AI Scientific Calculator
- AI Calculator Agent
- Multi AI Providers
- Provider Factory
- Ollama Integration
- OpenAI Integration
- Anthropic Integration
- History Manager
- Export Manager
- Professional UI
- Dashboard
- Settings
- Loading Spinner

---

# 🔮 Future Enhancements

Potential future improvements include:

- Formula Library
- Mathematical Graph Plotting
- Voice Assistant
- OCR Equation Recognition
- Additional AI Providers
- Improved Prompt Engineering
- Better Mathematical Formatting
- Performance Improvements

---

# 🤝 Contributing

Contributions are welcome.

Please read the documentation before submitting pull requests.

---

# 📄 License

This project is licensed under the **MIT License**.

See the LICENSE file for complete details.

---

# 👨‍💻 Author

**Satya Srinath Nekkanti**

---

# 📊 Project Status

| Item | Status |
|------|--------|
| Project | AI Scientific Calculator |
| Version | v2.0.0 |
| AI Calculator | ✅ Completed |
| Ollama Support | ✅ |
| OpenAI Support | ✅ |
| Anthropic Support | ✅ |
| AI Agent | ✅ |
| History Manager | ✅ |
| Export Manager | ✅ |
| Modern UI | ✅ |
| Documentation | ✅ |
| GitHub Ready | ✅ |
| Overall Status | ✅ Completed |

---

# ✅ Project Completion

The **AI Scientific Calculator v2.0** has been successfully completed.

### Completed Features

- ✅ AI Scientific Calculator
- ✅ AI Calculator Agent
- ✅ Prompt Engineering
- ✅ Multi AI Provider Architecture
- ✅ Ollama Integration
- ✅ OpenAI Integration
- ✅ Anthropic Integration
- ✅ Multiple AI Model Support
- ✅ History Manager
- ✅ Export Manager
- ✅ TXT Export
- ✅ PDF Export
- ✅ DOCX Export
- ✅ Markdown Export
- ✅ Professional User Interface
- ✅ Dashboard
- ✅ Settings
- ✅ Responsive Layout
- ✅ GitHub Ready
- ✅ Version **v2.0.0** Ready for Release

---

⭐ If you found this project useful, consider giving it a ⭐ on GitHub.