"""
AI Financial Coach - Main Streamlit Application
Powered by Google ADK and Gemini AI
"""
import streamlit as st
import os
import asyncio
import logging

from agents import FinanceAdvisorSystem
from ui import (
    display_budget_analysis,
    display_savings_strategy,
    display_debt_reduction,
    render_income_dependants_form,
    render_expenses_form,
    render_debt_form
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def render_sidebar():
    """Render sidebar with API key input and CSV template"""
    with st.sidebar:
        st.title("🔑 API Configuration")
        
        # API Key Input
        api_key = st.text_input(
            "Google API Key",
            type="password",
            help="Enter your Google Gemini API key. Get one at https://makersuite.google.com/app/apikey",
            placeholder="Enter your API key here..."
        )
        
        if api_key:
            # Store in session state
            st.session_state['api_key'] = api_key
            st.success("✅ API Key configured!")
        else:
            st.warning("⚠️ Please enter your API key to use the app")
        
        st.divider()
        
        # Info about API key
        with st.expander("ℹ️ How to get an API Key"):
            st.markdown("""
            1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
            2. Sign in with your Google account
            3. Click "Create API Key"
            4. Copy the key and paste it above
            
            **Note:** Your API key is only stored in your current session and is never saved.
            """)
        
        st.divider()
        
        st.caption(
            "This application uses Google's ADK (Agent Development Kit) "
            "and Gemini AI to provide personalized financial advice."
        )
        
        st.divider()
        
        # CSV template download
        st.subheader("📊 CSV Template")
        st.markdown("""
        Download the template CSV file with the required format:
        - Date (YYYY-MM-DD)
        - Category
        - Amount (numeric)
        """)
        
        # Create sample CSV content
        sample_csv = """Date,Category,Amount
2025-11-01,Housing,1200.00
2025-11-02,Food,150.50
2025-11-03,Transportation,45.00"""
        
        st.download_button(
            label="📥 Download CSV Template",
            data=sample_csv,
            file_name="expense_template.csv",
            mime="text/csv"
        )
        
        return api_key


def render_about_tab():
    """Render about tab content"""
    st.markdown("""
    ### About AI Financial Coach
    
    This application uses Google's Agent Development Kit (ADK) to provide comprehensive financial analysis 
    and advice through multiple specialized AI agents:
    
    1. **🔍 Budget Analysis Agent**
       - Analyzes spending patterns
       - Identifies areas for cost reduction
       - Provides actionable recommendations
    
    2. **💰 Savings Strategy Agent**
       - Creates personalized savings plans
       - Calculates emergency fund requirements
       - Suggests automation techniques
    
    3. **💳 Debt Reduction Agent**
       - Develops optimal debt payoff strategies
       - Compares different repayment methods
       - Provides actionable debt reduction tips
    
    ### Privacy & Security
    
    - All data is processed locally
    - No financial information is stored or transmitted
    - Secure API communication with Google's services
    
    ### Need Help?
    
    For support or questions:
    - Check the [documentation](https://github.com/S07singh/AI-Financial-Coach-Agent)
    - Report issues on [GitHub](https://github.com/S07singh/AI-Financial-Coach-Agent/issues)
    """)


def main():
    """Main application function"""
    # Page configuration
    st.set_page_config(
        page_title="AI Financial Coach with Google ADK",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Render sidebar and get API key
    api_key = render_sidebar()
    
    # Check API key
    if not api_key:
        st.error(
            "🔑 Please enter your Google API Key in the sidebar to use the application."
        )
        st.info(
            "👈 Enter your API key in the sidebar to get started. "
            "Don't have one? Get it free at [Google AI Studio](https://makersuite.google.com/app/apikey)"
        )
        st.stop()
    
    # Set API key as environment variable for the agents to use
    os.environ['GOOGLE_API_KEY'] = api_key
    
    # Main content
    st.title("📊 AI Financial Coach with Google ADK")
    st.caption("Powered by Google's Agent Development Kit (ADK) and Gemini AI")
    st.info(
        "This tool analyzes your financial data and provides tailored recommendations for budgeting, "
        "savings, and debt management using multiple specialized AI agents."
    )
    st.divider()
    
    # Create tabs for different sections
    input_tab, about_tab = st.tabs(["💼 Financial Information", "ℹ️ About"])
    
    with input_tab:
        st.header("Enter Your Financial Information")
        st.caption("All data is processed locally and not stored anywhere.")
        
        # Income and Dependants section
        with st.container():
            monthly_income, dependants = render_income_dependants_form()
        
        st.divider()
        
        # Expenses section
        with st.container():
            transactions_df, manual_expenses, use_manual_expenses = render_expenses_form()
        
        st.divider()
        
        # Debt Information section
        with st.container():
            debts = render_debt_form()
        
        st.divider()
        
        # Analysis button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            analyze_button = st.button(
                "🔄 Analyze My Finances",
                key="analyze_button",
                use_container_width=True,
                help="Click to get your personalized financial analysis"
            )
        
        # Handle analysis
        if analyze_button:
            # Validation
            if not use_manual_expenses and transactions_df is None:
                st.error("Please upload a valid transaction CSV file or choose manual entry.")
                return
            
            if use_manual_expenses and (not manual_expenses or not any(manual_expenses.values())):
                st.warning("No manual expenses entered. Analysis might be limited.")

            st.header("Financial Analysis Results")
            
            with st.spinner("🤖 AI agents are analyzing your financial data..."): 
                # Prepare financial data
                financial_data = {
                    "monthly_income": monthly_income,
                    "dependants": dependants,
                    "transactions": transactions_df.to_dict('records') if transactions_df is not None else None,
                    "manual_expenses": manual_expenses if use_manual_expenses else None,
                    "debts": debts
                }
                
                # Create finance system
                finance_system = FinanceAdvisorSystem()
                
                try:
                    # Run analysis
                    results = asyncio.run(finance_system.analyze_finances(financial_data))
                    
                    # Display results in tabs
                    result_tabs = st.tabs([
                        "💰 Budget Analysis", 
                        "📈 Savings Strategy", 
                        "💳 Debt Reduction"
                    ])
                    
                    with result_tabs[0]:
                        st.subheader("Budget Analysis")
                        if "budget_analysis" in results and results["budget_analysis"]:
                            display_budget_analysis(results["budget_analysis"])
                        else:
                            st.write("No budget analysis available.")
                    
                    with result_tabs[1]:
                        st.subheader("Savings Strategy")
                        if "savings_strategy" in results and results["savings_strategy"]:
                            display_savings_strategy(results["savings_strategy"])
                        else:
                            st.write("No savings strategy available.")
                    
                    with result_tabs[2]:
                        st.subheader("Debt Reduction Plan")
                        if "debt_reduction" in results and results["debt_reduction"]:
                            display_debt_reduction(results["debt_reduction"])
                        else:
                            st.write("No debt reduction plan available.")
                            
                except Exception as e:
                    st.error(f"An error occurred during analysis: {str(e)}")
                    logger.exception("Error during financial analysis")
    
    with about_tab:
        render_about_tab()


if __name__ == "__main__":
    main()