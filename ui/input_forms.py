"""
UI components for user input forms
"""
import streamlit as st
import pandas as pd
from io import StringIO
from typing import Dict, List, Tuple, Optional
from utils.helpers import validate_csv_format, parse_csv_transactions


def display_csv_preview(df: pd.DataFrame):
    """
    Display a preview of the CSV data with basic statistics
    
    Args:
        df: DataFrame containing transaction data
    """
    st.subheader("CSV Data Preview")
    
    # Show basic statistics
    total_transactions = len(df)
    total_amount = df['Amount'].sum()
    
    # Convert dates for display
    df_dates = pd.to_datetime(df['Date'])
    date_range = f"{df_dates.min().strftime('%Y-%m-%d')} to {df_dates.max().strftime('%Y-%m-%d')}"
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Transactions", total_transactions)
    with col2:
        st.metric("Total Amount", f"${total_amount:,.2f}")
    with col3:
        st.metric("Date Range", date_range)
    
    # Show category breakdown
    st.subheader("Spending by Category")
    category_totals = df.groupby('Category')['Amount'].agg(['sum', 'count']).reset_index()
    category_totals.columns = ['Category', 'Total Amount', 'Transaction Count']
    st.dataframe(category_totals)
    
    # Show sample transactions
    st.subheader("Sample Transactions")
    st.dataframe(df.head())


def render_income_dependants_form() -> Tuple[float, int]:
    """
    Render income and dependants input form
    
    Returns:
        Tuple of (monthly_income, dependants)
    """
    st.subheader("💰 Income & Household")
    income_col, dependants_col = st.columns([2, 1])
    
    with income_col:
        monthly_income = st.number_input(
            "Monthly Income ($)",
            min_value=0.0,
            step=100.0,
            value=3000.0,
            key="income",
            help="Enter your total monthly income after taxes"
        )
    
    with dependants_col:
        dependants = st.number_input(
            "Number of Dependants",
            min_value=0,
            step=1,
            value=0,
            key="dependants",
            help="Include all dependants in your household"
        )
    
    return monthly_income, dependants


def render_expenses_form() -> Tuple[Optional[pd.DataFrame], Dict[str, float], bool]:
    """
    Render expenses input form (CSV upload or manual entry)
    
    Returns:
        Tuple of (transactions_df, manual_expenses, use_manual_expenses)
    """
    st.subheader("💳 Expenses")
    expense_option = st.radio(
        "How would you like to enter your expenses?",
        ("📤 Upload CSV Transactions", "✍️ Enter Manually"),
        key="expense_option",
        horizontal=True
    )
    
    transaction_file = None
    manual_expenses = {}
    use_manual_expenses = False
    transactions_df = None

    if expense_option == "📤 Upload CSV Transactions":
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("""
            #### Upload your transaction data
            Your CSV file should have these columns:
            - 📅 Date (YYYY-MM-DD)
            - 📝 Category
            - 💲 Amount
            """)
            
            transaction_file = st.file_uploader(
                "Choose your CSV file",
                type=["csv"],
                key="transaction_file",
                help="Upload a CSV file containing your transactions"
            )
        
        if transaction_file is not None:
            # Validate CSV format
            is_valid, message = validate_csv_format(transaction_file)
            
            if is_valid:
                try:
                    # Parse CSV content
                    transaction_file.seek(0)
                    file_content = transaction_file.read()
                    parsed_data = parse_csv_transactions(file_content)
                    
                    # Create DataFrame
                    transactions_df = pd.DataFrame(parsed_data['transactions'])
                    
                    # Display preview
                    display_csv_preview(transactions_df)
                    
                    st.success("✅ Transaction file uploaded and validated successfully!")
                except Exception as e:
                    st.error(f"❌ Error processing CSV file: {str(e)}")
                    transactions_df = None
            else:
                st.error(message)
                transactions_df = None
    else:
        use_manual_expenses = True
        st.markdown("#### Enter your monthly expenses by category")
        
        # Define expense categories with emojis
        categories = [
            ("🏠 Housing", "Housing"),
            ("🔌 Utilities", "Utilities"),
            ("🍽️ Food", "Food"),
            ("🚗 Transportation", "Transportation"),
            ("🏥 Healthcare", "Healthcare"),
            ("🎭 Entertainment", "Entertainment"),
            ("👤 Personal", "Personal"),
            ("💰 Savings", "Savings"),
            ("📦 Other", "Other")
        ]
        
        # Create three columns for better layout
        col1, col2, col3 = st.columns(3)
        cols = [col1, col2, col3]
        
        # Distribute categories across columns
        for i, (emoji_cat, cat) in enumerate(categories):
            with cols[i % 3]:
                manual_expenses[cat] = st.number_input(
                    emoji_cat,
                    min_value=0.0,
                    step=50.0,
                    value=0.0,
                    key=f"manual_{cat}",
                    help=f"Enter your monthly {cat.lower()} expenses"
                )
        
        if manual_expenses and any(manual_expenses.values()):
            st.markdown("#### 📊 Summary of Entered Expenses")
            manual_df_disp = pd.DataFrame({
                'Category': list(manual_expenses.keys()),
                'Amount': list(manual_expenses.values())
            })
            manual_df_disp = manual_df_disp[manual_df_disp['Amount'] > 0]
            if not manual_df_disp.empty:
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.dataframe(
                        manual_df_disp,
                        column_config={
                            "Category": "Category",
                            "Amount": st.column_config.NumberColumn(
                                "Amount",
                                format="$%.2f"
                            )
                        },
                        hide_index=True
                    )
                with col2:
                    st.metric(
                        "Total Monthly Expenses",
                        f"${manual_df_disp['Amount'].sum():,.2f}"
                    )
    
    return transactions_df, manual_expenses, use_manual_expenses


def render_debt_form() -> List[Dict[str, float]]:
    """
    Render debt information input form
    
    Returns:
        List of debt dictionaries
    """
    st.subheader("🏦 Debt Information")
    st.info("Enter your debts to get personalized payoff strategies using both avalanche and snowball methods.")
    
    num_debts = st.number_input(
        "How many debts do you have?",
        min_value=0,
        max_value=10,
        step=1,
        value=0,
        key="num_debts"
    )
    
    debts = []
    if num_debts > 0:
        # Create columns for debts
        cols = st.columns(min(num_debts, 3))  # Max 3 columns per row
        for i in range(num_debts):
            col_idx = i % 3
            with cols[col_idx]:
                st.markdown(f"##### Debt #{i+1}")
                debt_name = st.text_input(
                    "Name",
                    value=f"Debt {i+1}",
                    key=f"debt_name_{i}",
                    help="Enter a name for this debt (e.g., Credit Card, Student Loan)"
                )
                debt_amount = st.number_input(
                    "Amount ($)",
                    min_value=0.01,
                    step=100.0,
                    value=1000.0,
                    key=f"debt_amount_{i}",
                    help="Enter the current balance of this debt"
                )
                interest_rate = st.number_input(
                    "Interest Rate (%)",
                    min_value=0.0,
                    max_value=100.0,
                    step=0.1,
                    value=5.0,
                    key=f"debt_rate_{i}",
                    help="Enter the annual interest rate"
                )
                min_payment = st.number_input(
                    "Minimum Payment ($)",
                    min_value=0.0,
                    step=10.0,
                    value=50.0,
                    key=f"debt_min_payment_{i}",
                    help="Enter the minimum monthly payment required"
                )
                
                debts.append({
                    "name": debt_name,
                    "amount": debt_amount,
                    "interest_rate": interest_rate,
                    "min_payment": min_payment
                })
                
                if col_idx == 2 or i == num_debts - 1:  # Add spacing after every 3 debts or last debt
                    st.markdown("---")
    
    return debts