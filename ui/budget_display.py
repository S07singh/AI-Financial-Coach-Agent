"""
UI components for displaying budget analysis results
"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import json
from typing import Dict, Any


def display_budget_analysis(analysis: Dict[str, Any]):
    """
    Display budget analysis results with visualizations
    
    Args:
        analysis: Dictionary containing budget analysis data
    """
    # Parse if string
    if isinstance(analysis, str):
        try:
            analysis = json.loads(analysis)
        except json.JSONDecodeError:
            st.error("Failed to parse budget analysis results")
            return
    
    if not isinstance(analysis, dict):
        st.error("Invalid budget analysis format")
        return
    
    # Spending by Category
    if "spending_categories" in analysis and analysis["spending_categories"]:
        st.subheader("Spending by Category")
        
        # Filter out zero amounts
        categories_with_spending = [cat for cat in analysis["spending_categories"] if cat["amount"] > 0]
        
        if categories_with_spending:
            fig = px.pie(
                values=[cat["amount"] for cat in categories_with_spending],
                names=[cat["category"] for cat in categories_with_spending],
                title="Your Spending Breakdown"
            )
            st.plotly_chart(fig)
        else:
            st.info("No spending data available to display.")
    elif "spending_categories" in analysis:
        st.info("No spending categories to display.")
    
    # Income vs Expenses
    if "total_expenses" in analysis:
        st.subheader("Income vs. Expenses")
        income = analysis.get("monthly_income", 0)
        expenses = analysis["total_expenses"]
        surplus_deficit = income - expenses
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=["Income", "Expenses"], 
            y=[income, expenses],
            marker_color=["green", "red"]
        ))
        fig.update_layout(title="Monthly Income vs. Expenses")
        st.plotly_chart(fig)
        
        st.metric(
            "Monthly Surplus/Deficit", 
            f"${surplus_deficit:.2f}", 
            delta=f"{surplus_deficit:.2f}"
        )
    
    # Recommendations
    if "recommendations" in analysis and analysis["recommendations"]:
        st.subheader("Spending Reduction Recommendations")
        for rec in analysis["recommendations"]:
            st.markdown(f"**{rec['category']}**: {rec['recommendation']}")
            if "potential_savings" in rec and rec["potential_savings"]:
                st.metric(f"Potential Monthly Savings", f"${rec['potential_savings']:.2f}")
    else:
        st.info("No specific recommendations at this time. Your budget looks well-balanced!")
