
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Page setup
st.set_page_config(
    page_title="GreenScope Analytics Data Infrastructure | Helping African Green Businesses Grow",
    page_icon="🌱",
    layout="wide"
)

# Simple green styling
st.markdown("""
<style>
    .big-title {
        font-size: 2.5rem;
        color: #2E7D32;
        text-align: center;
        font-weight: bold;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #e8f5e9;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #4CAF50;
    }
    .metric-green {
        color: #2E7D32;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar - simple choices
st.sidebar.markdown("## 🌱 GreenScope Analytics")
st.sidebar.markdown("*Helping African green businesses track and grow their impact*")
st.sidebar.markdown("---")

st.sidebar.markdown("### Choose Your Business Type")

business_type = st.sidebar.selectbox(
    "What kind of green business are you?",
    [
        "🌾 Sustainable Farming",
        "☀️ Solar Energy Company", 
        "♻️ Recycling/Waste Management",
        "🚛 Green Transport",
        "🏠 Eco-friendly Construction",
        "💼 Green Consulting"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Your Business Details")
company_name = st.sidebar.text_input("Your Company Name", "My Green Business")
months_in_operation = st.sidebar.slider("How many months have you been operating?", 1, 60, 12)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 What do you want to see?")
show_overview = st.sidebar.checkbox("Business Overview", True)
show_impact = st.sidebar.checkbox("Environmental Impact", True)
show_money = st.sidebar.checkbox("Money & Savings", True)
show_growth = st.sidebar.checkbox("Growth Opportunities", True)

# Main title
st.markdown('<div class="big-title">GreenScope Analytics</div>', unsafe_allow_html=True)
st.markdown(f'<div class="subtitle">Helping {company_name} grow sustainably</div>', unsafe_allow_html=True)

# Generate simple example data based on business type
def get_business_data(business_type, months):
    np.random.seed(42)

    # Different data for different business types
    profiles = {
        "🌾 Sustainable Farming": {
            "carbon_saved": 50,  # tonnes per month
            "revenue_per_month": 150000,  # KES
            "customers": 25,
            "growth_rate": 0.08,
            "main_impact": "CO2 saved from organic practices",
            "savings": "Reduced fertilizer costs"
        },
        "☀️ Solar Energy Company": {
            "carbon_saved": 120,
            "revenue_per_month": 450000,
            "customers": 15,
            "growth_rate": 0.15,
            "main_impact": "CO2 saved from clean energy",
            "savings": "Reduced electricity bills for customers"
        },
        "♻️ Recycling/Waste Management": {
            "carbon_saved": 80,
            "revenue_per_month": 200000,
            "customers": 40,
            "growth_rate": 0.12,
            "main_impact": "Waste diverted from landfills",
            "savings": "Waste disposal cost savings"
        },
        "🚛 Green Transport": {
            "carbon_saved": 90,
            "revenue_per_month": 300000,
            "customers": 30,
            "growth_rate": 0.10,
            "main_impact": "CO2 saved from electric/biofuel vehicles",
            "savings": "Fuel cost reductions"
        },
        "🏠 Eco-friendly Construction": {
            "carbon_saved": 60,
            "revenue_per_month": 600000,
            "customers": 8,
            "growth_rate": 0.06,
            "main_impact": "CO2 saved from green building materials",
            "savings": "Energy efficiency savings"
        },
        "💼 Green Consulting": {
            "carbon_saved": 30,
            "revenue_per_month": 250000,
            "customers": 12,
            "growth_rate": 0.20,
            "main_impact": "CO2 saved through client advice",
            "savings": "Operational efficiency gains"
        }
    }

    profile = profiles.get(business_type, profiles["🌾 Sustainable Farming"])

    # Create monthly data
    months_list = []
    for i in range(months):
        month_date = datetime.now() - timedelta(days=30*(months-i))
        growth = (1 + profile["growth_rate"]) ** i

        months_list.append({
            "Month": month_date.strftime("%b %Y"),
            "Carbon Saved (tonnes)": round(profile["carbon_saved"] * growth * (0.9 + np.random.random()*0.2)),
            "Revenue (KES)": round(profile["revenue_per_month"] * growth * (0.9 + np.random.random()*0.2)),
            "New Customers": round(profile["customers"] * growth * 0.1),
            "Total Customers": round(profile["customers"] * growth),
            "Money Saved by Clients": round(profile["revenue_per_month"] * 0.3 * growth)
        })

    return pd.DataFrame(months_list), profile

# Get the data
df, profile = get_business_data(business_type, months_in_operation)
latest = df.iloc[-1]
first = df.iloc[0]

# TOP METRICS - Simple cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🌍 Carbon Impact",
        value=f"{latest['Carbon Saved (tonnes)']:.0f} tonnes",
        delta=f"+{((latest['Carbon Saved (tonnes)'] - first['Carbon Saved (tonnes)']) / first['Carbon Saved (tonnes)'] * 100):.0f}% since start"
    )

with col2:
    st.metric(
        label="💰 Monthly Revenue",
        value=f"KES {latest['Revenue (KES)']:,.0f}",
        delta=f"+{((latest['Revenue (KES)'] - first['Revenue (KES)']) / first['Revenue (KES)'] * 100):.0f}% growth"
    )

with col3:
    st.metric(
        label="👥 Happy Customers",
        value=f"{latest['Total Customers']:.0f}",
        delta=f"+{latest['Total Customers'] - first['Total Customers']:.0f} new customers"
    )

with col4:
    st.metric(
        label="💵 Client Savings",
        value=f"KES {latest['Money Saved by Clients']:,.0f}",
        delta="Money you helped others save"
    )

st.markdown("---")

# TABS for different sections
tabs_to_show = []
if show_overview:
    tabs_to_show.append("📋 Business Overview")
if show_impact:
    tabs_to_show.append("🌍 Environmental Impact")
if show_money:
    tabs_to_show.append("💵 Money & Savings")
if show_growth:
    tabs_to_show.append("🚀 Growth Opportunities")

if tabs_to_show:
    tabs = st.tabs(tabs_to_show)
    tab_index = 0

    # TAB 1: Business Overview
    if show_overview:
        with tabs[tab_index]:
            st.markdown("### How Your Business is Doing")

            col1, col2 = st.columns([2, 1])

            with col1:
                # Simple line chart of revenue over time
                fig = px.line(
                    df, 
                    x="Month", 
                    y="Revenue (KES)",
                    title="Your Revenue Growth",
                    markers=True
                )
                fig.update_traces(line_color='#2E7D32', line_width=3)
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.markdown("#### 📊 Quick Stats")
                st.markdown(f"""
                **Total Revenue (All Time):**  
                KES {df['Revenue (KES)'].sum():,.0f}

                **Average Monthly Growth:**  
                {profile['growth_rate']*100:.0f}%

                **Total Carbon Saved:**  
                {df['Carbon Saved (tonnes)'].sum():.0f} tonnes

                **Customer Growth:**  
                From {first['Total Customers']:.0f} to {latest['Total Customers']:.0f}
                """)

                st.markdown("---")
                st.markdown(f"#### 💡 What This Means")
                st.info(f"{profile['main_impact']}. Your business is helping fight climate change while making money!")

            # Business health indicators
            st.markdown("#### 🏥 Business Health Check")

            health_col1, health_col2, health_col3 = st.columns(3)

            with health_col1:
                if latest['Revenue (KES)'] > first['Revenue (KES)'] * 1.5:
                    st.success("✅ **Revenue:** Growing well!")
                elif latest['Revenue (KES)'] > first['Revenue (KES)']:
                    st.warning("⚠️ **Revenue:** Growing slowly")
                else:
                    st.error("❌ **Revenue:** Needs attention")

            with health_col2:
                if latest['Total Customers'] > first['Total Customers'] * 1.3:
                    st.success("✅ **Customers:** Growing fast!")
                elif latest['Total Customers'] > first['Total Customers']:
                    st.warning("⚠️ **Customers:** Growing slowly")
                else:
                    st.error("❌ **Customers:** Not growing")

            with health_col3:
                if latest['Carbon Saved (tonnes)'] > 50:
                    st.success("✅ **Impact:** High environmental impact!")
                elif latest['Carbon Saved (tonnes)'] > 20:
                    st.warning("⚠️ **Impact:** Moderate impact")
                else:
                    st.info("ℹ️ **Impact:** Building up impact")

        tab_index += 1

    # TAB 2: Environmental Impact
    if show_impact:
        with tabs[tab_index]:
            st.markdown("### Your Environmental Impact")
            st.markdown(f"*{profile['main_impact']}*")

            col1, col2 = st.columns([2, 1])

            with col1:
                # Carbon saved over time
                fig = px.bar(
                    df,
                    x="Month",
                    y="Carbon Saved (tonnes)",
                    title="Carbon Saved Each Month (Tonnes)",
                    color="Carbon Saved (tonnes)",
                    color_continuous_scale="Greens"
                )
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                total_carbon = df['Carbon Saved (tonnes)'].sum()

                st.markdown("#### 🌍 Real-World Impact")
                st.markdown(f"""
                **Total Carbon Saved:**  
                {total_carbon:.0f} tonnes

                **That's like:**
                - Planting {total_carbon * 45:.0f} trees
                - Taking {total_carbon * 4:.0f} cars off the road for a year
                - Saving {total_carbon * 1200:.0f} liters of fuel
                """)

                st.markdown("---")
                st.markdown("#### 🎯 SDG Alignment")
                st.success("✅ SDG 13: Climate Action")
                if "Solar" in business_type:
                    st.success("✅ SDG 7: Affordable Clean Energy")
                if "Farming" in business_type:
                    st.success("✅ SDG 2: Zero Hunger")
                if "Recycling" in business_type:
                    st.success("✅ SDG 12: Responsible Consumption")

            # Impact breakdown
            st.markdown("#### 📈 Your Impact Journey")
            st.line_chart(df.set_index('Month')[['Carbon Saved (tonnes)', 'Total Customers']])

        tab_index += 1

    # TAB 3: Money & Savings
    if show_money:
        with tabs[tab_index]:
            st.markdown("### Money & Savings")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("#### 💰 Your Revenue")
                fig = px.area(
                    df,
                    x="Month",
                    y="Revenue (KES)",
                    title="Money Coming In",
                    color_discrete_sequence=['#2E7D32']
                )
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)

            with col2:
                st.markdown("#### 💵 Money You Save Clients")
                fig = px.bar(
                    df,
                    x="Month",
                    y="Money Saved by Clients",
                    title="Value You Create for Others",
                    color_discrete_sequence=['#4CAF50']
                )
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)

            # Financial summary
            st.markdown("#### 💡 Financial Insights")
            total_revenue = df['Revenue (KES)'].sum()
            total_client_savings = df['Money Saved by Clients'].sum()

            insight_col1, insight_col2, insight_col3 = st.columns(3)

            with insight_col1:
                st.metric(
                    "Total Money Made",
                    f"KES {total_revenue:,.0f}",
                    "Revenue to date"
                )

            with insight_col2:
                st.metric(
                    "Total Value Created",
                    f"KES {total_revenue + total_client_savings:,.0f}",
                    "For you + clients"
                )

            with insight_col3:
                avg_monthly = df['Revenue (KES)'].mean()
                st.metric(
                    "Average Monthly Revenue",
                    f"KES {avg_monthly:,.0f}",
                    "Steady income"
                )

            st.markdown(f"""
            <div class="info-box">
            <strong>💡 What this means:</strong> {profile['savings']}. 
            Your green business doesn't just help the planet - it makes financial sense too!
            </div>
            """, unsafe_allow_html=True)

        tab_index += 1

    # TAB 4: Growth Opportunities
    if show_growth:
        with tabs[tab_index]:
            st.markdown("### 🚀 How to Grow Your Green Business")

            # Simple recommendations based on business type
            recommendations = {
                "🌾 Sustainable Farming": [
                    ("Get certified organic", "Charge 20-30% premium prices", "High"),
                    ("Sell directly to restaurants", "Cut out middlemen, higher margins", "Medium"),
                    ("Start a CSA program", "Regular income from subscribers", "Medium"),
                    ("Add value (processing)", "Make jams, dried fruits, etc.", "High")
                ],
                "☀️ Solar Energy Company": [
                    ("Offer financing plans", "Let customers pay monthly", "High"),
                    ("Target businesses", "Bigger contracts, steady work", "High"),
                    ("Add maintenance contracts", "Recurring revenue stream", "Medium"),
                    ("Partner with builders", "New construction installations", "Medium")
                ],
                "♻️ Recycling/Waste Management": [
                    ("Get corporate contracts", "Stable, large-volume business", "High"),
                    ("Sell processed materials", "Plastic pellets, compost, etc.", "High"),
                    ("Offer waste audits", "Consulting service for companies", "Medium"),
                    ("Expand collection routes", "More customers, more volume", "Medium")
                ],
                "🚛 Green Transport": [
                    ("Partner with delivery apps", "Steady demand for eco-deliveries", "High"),
                    ("Corporate shuttle services", "Regular contracts with offices", "High"),
                    ("Airport/green hotel transfers", "Premium eco-conscious travelers", "Medium"),
                    ("Add cargo bikes for last-mile", "Cheaper, faster in traffic", "Medium")
                ],
                "🏠 Eco-friendly Construction": [
                    ("Get green building certified", "Access to premium projects", "High"),
                    ("Partner with architects", "Early involvement in projects", "High"),
                    ("Offer energy audits", "Additional service revenue", "Medium"),
                    ("Train other builders", "Share knowledge, get paid", "Medium")
                ],
                "💼 Green Consulting": [
                    ("Create online courses", "Scale beyond one-on-one", "High"),
                    ("Write industry reports", "Sell insights to big companies", "High"),
                    ("Get certified (LEAP, etc.)", "Credibility for bigger contracts", "Medium"),
                    ("Partner with government", "Policy consulting opportunities", "Medium")
                ]
            }

            recs = recommendations.get(business_type, [])

            st.markdown("#### 💡 Smart Growth Ideas for Your Business")

            for i, (idea, benefit, priority) in enumerate(recs, 1):
                priority_color = "🟢" if priority == "High" else "🟡"
                with st.expander(f"{priority_color} Idea {i}: {idea}"):
                    st.markdown(f"**Benefit:** {benefit}")
                    st.markdown(f"**Priority:** {priority}")

                    if st.button(f"Mark as 'To Do'", key=f"todo_{i}"):
                        st.success(f"Added '{idea}' to your action plan!")

            # Growth projection
            st.markdown("---")
            st.markdown("#### 📈 Where You Could Be in 1 Year")

            projection_months = 12
            current_revenue = latest['Revenue (KES)']
            growth_rate = profile['growth_rate']

            future_revenue = current_revenue * ((1 + growth_rate) ** projection_months)

            proj_col1, proj_col2 = st.columns(2)

            with proj_col1:
                st.metric(
                    "If you keep growing at current rate:",
                    f"KES {future_revenue:,.0f}/month",
                    f"+{((future_revenue - current_revenue) / current_revenue * 100):.0f}% revenue"
                )

            with proj_col2:
                future_carbon = latest['Carbon Saved (tonnes)'] * ((1 + growth_rate) ** projection_months)
                st.metric(
                    "Your future environmental impact:",
                    f"{future_carbon:.0f} tonnes/month",
                    "Even bigger climate impact!"
                )

            st.info("💡 **Tip:** These projections assume you keep doing what you're doing. Implement the growth ideas above to grow even faster!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 20px;">
    <strong>GreenScope Analytics</strong> | Helping African Green Businesses Thrive<br>
    🌱 Track Impact • 💰 Grow Revenue • 🌍 Save the Planet<br>
    <a href="mailto:info@greenscopeanalytics.com">info@greenscopeanalytics.com</a> | +254 797 576 079
</div>
""", unsafe_allow_html=True)