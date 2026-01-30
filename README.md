# AI Financial Coach with Google ADK

A comprehensive financial analysis application powered by Google's Agent Development Kit (ADK) and Gemini AI. This application uses multiple specialized AI agents to provide personalized financial advice for budgeting, savings, and debt management.

## Features

- **Budget Analysis**: Analyzes spending patterns and provides actionable recommendations
- **Savings Strategy**: Creates personalized savings plans and emergency fund recommendations
- **Debt Reduction**: Develops optimal debt payoff strategies using avalanche and snowball methods
- **Interactive UI**: Clean, intuitive Streamlit interface with visualizations
- **CSV Support**: Upload transaction data or enter expenses manually

## Project Structure

```
finance_advisor/
├── agents/
│   ├── __init__.py
│   ├── agent_config.py      # Agent configurations
│   └── finance_system.py    # Main finance advisor system
├── models/
│   ├── __init__.py
│   └── schemas.py           # Pydantic data models
├── ui/
│   ├── __init__.py
│   ├── budget_display.py    # Budget analysis UI
│   ├── savings_display.py   # Savings strategy UI
│   ├── debt_display.py      # Debt reduction UI
│   └── input_forms.py       # Input form components
├── utils/
│   ├── __init__.py
│   └── helpers.py           # Utility functions
├── app.py                   # Main Streamlit application
├── requirements.txt         # Python dependencies    
└── README.md               # This file
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd finance_advisor
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your Google API key
```

## Configuration

Create a `.env` file in the project root with your Google API key:

```
GOOGLE_API_KEY=your_gemini_api_key_here
```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

### How to Use

1. **Enter Income & Household Info**: Provide your monthly income and number of dependants
2. **Add Expenses**: Either upload a CSV file or manually enter expenses by category
3. **Add Debts** (optional): Enter information about any debts you have
4. **Analyze**: Click the "Analyze My Finances" button to get personalized recommendations

### CSV Format

If uploading transaction data, your CSV file should have the following columns:
- `Date`: Transaction date (YYYY-MM-DD format)
- `Category`: Expense category
- `Amount`: Transaction amount (numeric)

Example:
```csv
Date,Category,Amount
2025-11-01,Housing,1200.00
2025-11-02,Food,150.50
2025-11-03,Transportation,45.00
```

## AI Agents

The application uses three specialized agents:

1. **Budget Analysis Agent**: Analyzes spending patterns and identifies cost reduction opportunities
2. **Savings Strategy Agent**: Creates personalized savings plans based on budget analysis
3. **Debt Reduction Agent**: Develops optimal debt payoff strategies

These agents work sequentially, with each agent building on the analysis of the previous one.

## Components

### Models (`models/`)
- Pydantic schemas for data validation and type safety
- Defines structures for budget analysis, savings strategy, and debt reduction

### Agents (`agents/`)
- Agent configuration and creation
- Finance advisor system orchestration
- Session management and data preprocessing

### UI (`ui/`)
- Display components for analysis results
- Input forms for user data collection
- Visualization using Plotly

### Utils (`utils/`)
- Helper functions for data parsing
- CSV validation and processing
- JSON parsing utilities

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.