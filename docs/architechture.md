# 🏗 Project Architecture

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red?logo=streamlit)
![Architecture](https://img.shields.io/badge/Architecture-Modular-success)
![Version](https://img.shields.io/badge/Version-v1.0.0-success)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

# 📌 Overview

The **Scientific Calculator** follows a **modular software architecture**, where every major functionality is implemented as an independent module.

This architecture improves:

- Readability
- Maintainability
- Scalability
- Reusability
- Unit Testing
- Future Enhancement

Each component performs a specific responsibility and communicates with other components through well-defined interfaces.

---

# 🏛 Architecture Diagram

```
                    User
                      │
                      ▼
            Streamlit User Interface
                      │
                      ▼
             Calculator Agent Layer
                      │
 ┌────────────────────┼────────────────────┐
 │                    │                    │
 ▼                    ▼                    ▼
Basic           Scientific           Algebra
Calculator      Calculator          Calculator
 │                    │                    │
 ├────────────────────┼────────────────────┤
 ▼                    ▼                    ▼
 Matrix          Statistics          Graph Plotter
 │                    │                    │
 ├────────────────────┼────────────────────┤
 ▼                    ▼                    ▼
 Finance         Converter          Number Theory
 │                    │                    │
 ├────────────────────┼────────────────────┤
 ▼                    ▼                    ▼
 Advanced Math    Dashboard          Settings
                      │
                      ▼
               History Manager
                      │
                      ▼
                Export Manager
```

---

# 📂 Project Structure

```
Scientific-Calculator/
│
├── agents/
│   └── calculator_agent.py
│
├── assets/
│
├── docs/
│   ├── INTRODUCTION.md
│   ├── ARCHITECTURE.md
│   ├── SYSTEMDESIGN.md
│   ├── DESIGNER.md
│   ├── DOCUMENTATION.md
│   ├── PROJECT_NOTES.md
│   ├── STEPS.md
│   ├── PLANNER.md
│   ├── INTERVIEW.md
│   ├── RESUMEBULLETS.md
│   ├── CONTRIBUTING.md
│   ├── CHANGELOG.md
│   └── PROBLEMS.md
│
├── tests/
│
├── utils/
│   ├── arithmetic.py
│   ├── scientific.py
│   ├── algebra.py
│   ├── matrix.py
│   ├── statistics.py
│   ├── graph.py
│   ├── finance.py
│   ├── converter.py
│   ├── number_theory.py
│   ├── advanced_math.py
│   ├── history.py
│   ├── exporter.py
│   ├── dashboard.py
│   └── settings.py
│
├── app.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

# 🧩 Module Responsibilities

## app.py

- Application Entry Point
- Streamlit Configuration
- Loads Calculator Agent
- Starts User Interface

---

## Calculator Agent

Responsible for:

- User Interface
- Navigation
- Tabs
- Event Handling
- Session Management
- Communication between modules

---

## Mathematical Modules

### Basic Calculator

Provides

- Addition
- Subtraction
- Multiplication
- Division
- Expression Evaluation

---

### Scientific Calculator

Provides

- Trigonometric Functions
- Logarithms
- Powers
- Roots
- Factorials
- Constants

---

### Algebra Module

Supports

- Simplify
- Expand
- Factor
- Solve
- Differentiate
- Integrate

---

### Matrix Module

Supports

- Addition
- Multiplication
- Inverse
- Determinant
- Rank
- Eigenvalues
- Eigenvectors

---

### Statistics Module

Supports

- Mean
- Median
- Mode
- Variance
- Standard Deviation
- Quartiles
- Range

---

### Graph Plotter

Supports

- Function Plotting
- Custom Range
- PNG Export
- Graph Visualization

---

### Finance Module

Supports

- EMI
- GST
- Discount
- Profit & Loss
- Simple Interest
- Compound Interest

---

### Converter Module

Supports

- Length
- Weight
- Temperature
- Speed
- Time

---

### Number Theory

Supports

- Prime Check
- GCD
- LCM
- Fibonacci
- Armstrong Number
- Perfect Number

---

### Advanced Mathematics

Supports

- Equation Solver
- Polynomial Roots
- Complex Numbers
- Differentiation
- Integration
- Vector Operations

---

# 📊 Supporting Modules

## History Manager

Responsible for

- Saving Calculations
- Search
- Delete
- Clear History

---

## Export Manager

Responsible for exporting

- TXT
- CSV
- JSON
- Markdown

---

## Dashboard

Displays

- Statistics
- Recent Calculations
- Usage Summary

---

## Settings

Stores

- Theme
- Precision
- Angle Mode
- History Limit

---

# 🔄 Application Workflow

```
User

↓

Enter Input

↓

Calculator Agent

↓

Requested Module

↓

Perform Calculation

↓

Display Result

↓

Save History

↓

Optional Export
```

---

# 🛡 Architecture Advantages

- Modular Design
- High Cohesion
- Low Coupling
- Easy Testing
- Better Maintenance
- Easy Future Expansion
- Professional Folder Structure
- Reusable Components
- Cleaner Codebase

---

# 🎯 Design Principles

The project follows:

- Object-Oriented Programming
- Modular Programming
- Separation of Concerns
- Single Responsibility Principle
- Reusable Utility Classes
- Clean Code Practices

---

# 📚 Related Documents

- README.md
- INTRODUCTION.md
- SYSTEMDESIGN.md
- DESIGNER.md
- DOCUMENTATION.md

---

# 📊 Project Status

| Item | Status |
|------|--------|
| Project | Scientific Calculator |
| Version | v1.0.0 |
| Current Phase | Phase 7 – GitHub |
| Overall Status | ✅ Completed |
| Unit Tests | ✅ 73 Passed |
| Documentation | ✅ Completed |
| GitHub Ready | ✅ Yes |

---

# 🚀 Future Updates

Although **Scientific Calculator v1.0.0** is considered feature-complete, future versions may include:

- Improved architecture
- Performance optimization
- UI enhancements
- Additional mathematical modules
- Community contributions
- Dependency updates

No major functionality is currently planned for **v1.x**.

---

# ✅ Project Completion

The **Scientific Calculator** project has been successfully completed through **Phase 7**.

- ✅ All planned features have been implemented.
- ✅ Complete modular architecture has been designed.
- ✅ All documentation has been completed.
- ✅ 73 unit tests have passed successfully.
- ✅ Repository is organized and GitHub-ready.
- ✅ Version **v1.0.0** is ready for release.

---

# 📄 License

This project is licensed under the **MIT License**.

See the root **LICENSE** file for complete details.

---

⭐ If you found this project helpful, consider giving it a ⭐ on GitHub.