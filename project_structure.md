# Finance Advisor - Restructured Project Overview

## Project Structure

```
finance_advisor/
│
├── agents/                          # AI Agent Configurations and System
│   ├── __init__.py                 # Package initialization
│   ├── agent_config.py             # Individual agent configurations
│   └── finance_system.py           # Main FinanceAdvisorSystem class
│
├── models/                          # Data Models and Schemas
│   ├── __init__.py                 # Package initialization
│   └── schemas.py                  # Pydantic models for validation
│
├── ui/                              # User Interface Components
│   ├── __init__.py                 # Package initialization
│   ├── budget_display.py           # Budget analysis visualization
│   ├── savings_display.py          # Savings strategy visualization
│   ├── debt_display.py             # Debt reduction visualization
│   └── input_forms.py              # User input forms
│
├── utils/                           # Utility Functions
│   ├── __init__.py                 # Package initialization
│   └── helpers.py                  # Helper functions for data processing
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variable template
├── .gitignore                      # Git ignore rules
└── README.md                       # Project documentation
```

## Component Breakdown

### 1. Agents Module (`agents/`)

**agent_config.py**
- `create_budget_analysis_agent()`: Creates the budget analysis agent
- `create_savings_strategy_agent()`: Creates the savings strategy agent
- `create_debt_reduction_agent()`: Creates the debt reduction agent

**finance_system.py**
- `FinanceAdvisorSystem`: Main class that orchestrates all agents
  - `__init__()`: Initializes agents and coordinator
  - `analyze_finances()`: Main analysis method
  - `_preprocess_transactions()`: Preprocesses transaction data
  - `_preprocess_manual_expenses()`: Preprocesses manual expense data
  - `_create_default_results()`: Creates fallback results

### 2. Models Module (`models/`)

**schemas.py**
All Pydantic models for data validation:
- `SpendingCategory`, `SpendingRecommendation`, `BudgetAnalysis`
- `EmergencyFund`, `SavingsRecommendation`, `AutomationTechnique`, `SavingsStrategy`
- `Debt`, `PayoffPlan`, `PayoffPlans`, `DebtRecommendation`, `DebtReduction`

### 3. UI Module (`ui/`)

**budget_display.py**
- `display_budget_analysis()`: Displays budget analysis with charts

**savings_display.py**
- `display_savings_strategy()`: Displays savings recommendations

**debt_display.py**
- `display_debt_reduction()`: Displays debt payoff plans

**input_forms.py**
- `render_income_dependants_form()`: Income and dependants input
- `render_expenses_form()`: Expense input (CSV or manual)
- `render_debt_form()`: Debt information input
- `display_csv_preview()`: Preview uploaded CSV data

### 4. Utils Module (`utils/`)

**helpers.py**
- `parse_json_safely()`: Safe JSON parsing
- `parse_csv_transactions()`: Parse CSV transaction files
- `validate_csv_format()`: Validate CSV file format

### 5. Main Application (`app.py`)

**Functions:**
- `render_sidebar()`: Renders sidebar with templates
- `render_about_tab()`: Renders about information
- `main()`: Main application entry point

## Key Improvements Over Original Code

1. **Modularity**: Code is split into logical modules for easier maintenance
2. **Separation of Concerns**: UI, business logic, and data models are separated
3. **Reusability**: Components can be easily reused or modified
4. **Testability**: Individual modules can be tested independently
5. **Readability**: Smaller, focused files are easier to understand
6. **Scalability**: New agents or features can be added without modifying existing code

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment:
   ```bash
   cp .env.example .env
   # Add your GOOGLE_API_KEY to .env
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```

## Adding New Features

### Adding a New Agent:
1. Create agent function in `agents/agent_config.py`
2. Add to coordinator in `agents/finance_system.py`
3. Create display component in `ui/`
4. Update main app to show results

### Adding New Data Models:
1. Define Pydantic model in `models/schemas.py`
2. Export in `models/__init__.py`
3. Use in agent configuration

### Adding New UI Components:
1. Create new file in `ui/` directory
2. Export in `ui/__init__.py`
3. Import and use in `app.py`

## Dependencies

- `streamlit`: Web application framework
- `pandas`: Data manipulation
- `plotly`: Interactive visualizations
- `pydantic`: Data validation
- `google-adk`: Google Agent Development Kit
- `python-dotenv`: Environment variable management