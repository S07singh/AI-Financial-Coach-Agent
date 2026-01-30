# AI Financial Coach with Google ADK

A **multi-agent AI-powered financial analysis application** built using **Google’s Agent Development Kit (ADK)** and **Gemini AI**.
The system coordinates multiple specialized agents to deliver **personalized insights for budgeting, savings planning, and debt management**.

---

## ✨ Features

* **Budget Analysis** – Analyzes spending patterns and generates actionable recommendations
* **Savings Strategy** – Creates personalized savings plans and emergency fund guidance
* **Debt Reduction** – Produces optimized debt payoff strategies using **Avalanche** and **Snowball** methods
* **Interactive UI** – Clean Streamlit interface with Plotly visualizations
* **Flexible Input** – Upload CSV transaction data or enter expenses manually

---

## 📁 Project Structure

```
finance_advisor/
├── agents/
│   ├── __init__.py
│   ├── agent_config.py      # Agent configurations
│   └── finance_system.py    # Multi-agent orchestration logic
├── models/
│   ├── __init__.py
│   └── schemas.py           # Pydantic data models
├── ui/
│   ├── __init__.py
│   ├── budget_display.py    # Budget analysis UI
│   ├── savings_display.py   # Savings strategy UI
│   ├── debt_display.py      # Debt reduction UI
│   └── input_forms.py       # User input components
├── utils/
│   ├── __init__.py
│   └── helpers.py           # Utility & validation helpers
├── app.py                   # Main Streamlit application
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```


## ⚙️ Installation

1. **Clone the repository**

```bash
git clone <repository-url>
cd finance_advisor
```

2. **Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## 🔐 Configuration (IMPORTANT)

The application requires a **Google Gemini API key**, which is provided **via the Streamlit sidebar at runtime**.

### How it works

1. Launch the Streamlit app
2. Enter your **Gemini API key** in the **sidebar input field**
3. The key is used **only for the active session** and is **not stored or logged**

---

## ▶️ Usage

Run the Streamlit application:

```bash
python -m streamlit run app.py
```

The app will open at:
`http://localhost:8501`

---

## 🧭 How to Use

1. **Enter Income & Household Info** – Monthly income and number of dependants
2. **Add Expenses** – Upload a CSV file or enter expenses manually
3. **Add Debts (Optional)** – Provide debt details for payoff analysis
4. **Analyze** – Click **“Analyze My Finances”** to generate AI-powered insights

---

## 📄 CSV Format

If uploading transactions, the CSV must include:

* `Date` – YYYY-MM-DD
* `Category` – Expense category
* `Amount` – Numeric value

Example:

```csv
Date,Category,Amount
2025-11-01,Housing,1200.00
2025-11-02,Food,150.50
2025-11-03,Transportation,45.00
```

---

## 🤖 AI Agent Architecture

The system uses **three sequential AI agents**, each specializing in a specific financial domain:

1. **Budget Analysis Agent**

   * Categorizes expenses
   * Identifies spending patterns and cost-saving opportunities

2. **Savings Strategy Agent**

   * Recommends emergency fund size
   * Suggests savings allocations and automation techniques

3. **Debt Reduction Agent**

   * Generates optimized payoff strategies
   * Compares Avalanche vs Snowball methods

Each agent builds on the output of the previous one using shared state management.

---

## 🧩 Components Overview

### Models (`models/`)

* Pydantic schemas for strict data validation
* Ensures structured and reliable LLM outputs

### Agents (`agents/`)

* Multi-agent orchestration using Google ADK
* Session management and financial data preprocessing

### UI (`ui/`)

* Modular Streamlit components
* Interactive Plotly visualizations

### Utils (`utils/`)

* CSV parsing and validation
* JSON handling and helper utilities

---

## 🤝 Contributing

Contributions are welcome!
Feel free to open an issue or submit a pull request.

---