"""
UI components for displaying debt reduction plan results
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
from typing import Dict, Any


def display_debt_reduction(plan: Dict[str, Any]):
    """
    Display debt reduction plan with visualizations
    
    Args:
        plan: Dictionary containing debt reduction plan data
    """
    # Parse if string
    if isinstance(plan, str):
        try:
            plan = json.loads(plan)
        except json.JSONDecodeError:
            st.error("Failed to parse debt reduction results")
            return
    
    if not isinstance(plan, dict):
        st.error("Invalid debt reduction format")
        return
    
    # Total Debt
    if "total_debt" in plan:
        if plan["total_debt"] > 0:
            st.metric("Total Debt", f"${plan['total_debt']:.2f}")
        else:
            st.success("🎉 Debt-Free Status: $0.00")
            st.info("Congratulations! You have no outstanding debts. Focus on building your savings and investments.")
    
    # Debt List
    if "debts" in plan and plan["debts"]:
        st.subheader("Your Debts")
        debt_df = pd.DataFrame(plan["debts"])
        
        if not debt_df.empty:
            st.dataframe(debt_df)
            
            fig = px.bar(
                debt_df, 
                x="name", 
                y="amount", 
                color="interest_rate",
                labels={
                    "name": "Debt", 
                    "amount": "Amount ($)", 
                    "interest_rate": "Interest Rate (%)"
                },
                title="Debt Breakdown"
            )
            st.plotly_chart(fig)
    elif "debts" in plan and not plan["debts"]:
        st.info("🎉 No debts to display. Great job maintaining a debt-free status!")
    
    # Payoff Plans
    if "payoff_plans" in plan and "debts" in plan and plan["debts"]:
        st.subheader("Debt Payoff Plans")
        tabs = st.tabs(["Avalanche Method", "Snowball Method", "Comparison"])
        
        # Avalanche Method
        with tabs[0]:
            st.markdown("### Avalanche Method (Highest Interest First)")
            if "avalanche" in plan["payoff_plans"]:
                avalanche = plan["payoff_plans"]["avalanche"]
                st.markdown(f"**Total Interest Paid**: ${avalanche['total_interest']:.2f}")
                st.markdown(f"**Time to Debt Freedom**: {avalanche['months_to_payoff']} months")
                
                if "monthly_payment" in avalanche:
                    st.markdown(f"**Recommended Monthly Payment**: ${avalanche['monthly_payment']:.2f}")
        
        # Snowball Method
        with tabs[1]:
            st.markdown("### Snowball Method (Smallest Balance First)")
            if "snowball" in plan["payoff_plans"]:
                snowball = plan["payoff_plans"]["snowball"]
                st.markdown(f"**Total Interest Paid**: ${snowball['total_interest']:.2f}")
                st.markdown(f"**Time to Debt Freedom**: {snowball['months_to_payoff']} months")
                
                if "monthly_payment" in snowball:
                    st.markdown(f"**Recommended Monthly Payment**: ${snowball['monthly_payment']:.2f}")
        
        # Comparison
        with tabs[2]:
            st.markdown("### Method Comparison")
            if "avalanche" in plan["payoff_plans"] and "snowball" in plan["payoff_plans"]:
                avalanche = plan["payoff_plans"]["avalanche"]
                snowball = plan["payoff_plans"]["snowball"]
                
                comparison_data = {
                    "Method": ["Avalanche", "Snowball"],
                    "Total Interest": [avalanche["total_interest"], snowball["total_interest"]],
                    "Months to Payoff": [avalanche["months_to_payoff"], snowball["months_to_payoff"]]
                }
                comparison_df = pd.DataFrame(comparison_data)
                
                st.dataframe(comparison_df)
                
                fig = go.Figure(data=[
                    go.Bar(name="Total Interest", x=comparison_df["Method"], y=comparison_df["Total Interest"]),
                    go.Bar(name="Months to Payoff", x=comparison_df["Method"], y=comparison_df["Months to Payoff"])
                ])
                fig.update_layout(barmode='group', title="Debt Payoff Method Comparison")
                st.plotly_chart(fig)
    
    # Recommendations
    if "recommendations" in plan:
        st.subheader("Debt Reduction Recommendations")
        for rec in plan["recommendations"]:
            st.markdown(f"**{rec['title']}**: {rec['description']}")
            if "impact" in rec:
                st.markdown(f"_Impact: {rec['impact']}_")
