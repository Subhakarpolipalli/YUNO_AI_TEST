import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Argentina Installment Strategy",
    page_icon="🇦🇷",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
st.markdown(
    """
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #13315C;
}

.metric-card {
    background: #F7F9FC;
    padding: 18px;
    border-radius: 15px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    text-align: center;
    margin-bottom: 0.5rem;
}

.metric-title {
    font-size: 15px;
    color: #666;
    margin-bottom: 6px;
}

.metric-value {
    font-size: 34px;
    font-weight: bold;
    color: #0E4D92;
}

.green-box {
    background: #E8F5E9;
    padding: 20px;
    border-radius: 12px;
    border-left: 8px solid #2E7D32;
}

.section-box {
    background: white;
    padding: 18px;
    border-radius: 10px;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.05);
    margin-bottom: 1rem;
}
</style>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Shared data
# ---------------------------------------------------------------------------
STRATEGY_DF = pd.DataFrame(
    {
        "Strategy": ["Path A", "Path B", "Path C ✅", "Path D"],
        "Description": [
            "Raise Prices",
            "Partner A Exclusivity",
            "Native Installment Orchestration",
            "Sunset Installments",
        ],
        "Profitability": ["⭐⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐", "⭐⭐⭐"],
        "Growth Potential": ["⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐⭐", "⭐"],
        "Strategic Flexibility": ["⭐⭐", "⭐", "⭐⭐⭐⭐⭐", "⭐"],
        "Risk": ["Medium", "High", "Medium", "High"],
        "Recommendation": ["Reject", "Reject", "Recommended", "Reject"],
    }
)

SCORE_DF = pd.DataFrame(
    {
        "Criteria": [
            "Profitability",
            "Growth",
            "Strategic Flexibility",
            "Merchant Retention",
            "Execution Complexity",
        ],
        "Path A": [4, 2, 2, 1, 5],
        "Path B": [4, 3, 1, 5, 4],
        "Path C": [5, 5, 5, 5, 3],
        "Path D": [3, 1, 1, 1, 5],
    }
)

RADAR_CATEGORIES = [
    "Profitability",
    "Growth",
    "Flexibility",
    "Merchant Retention",
    "Execution Simplicity",
]

RADAR_PATHS = {
    "Path A": [4, 2, 2, 1, 5],
    "Path B": [4, 3, 1, 5, 4],
    "Path C": [5, 5, 5, 5, 3],
    "Path D": [3, 1, 1, 1, 5],
}

FINANCIAL_TABLE = pd.DataFrame(
    {
        "Metric": [
            "Existing Annual TPV",
            "Enterprise Pipeline",
            "Projected TPV",
            "Merchant Take Rate",
            "Gross Revenue",
            "Processing Costs",
            "Engineering Investment",
            "Contribution Profit",
        ],
        "Projected Value": [
            "$73.4M",
            "$89M",
            "$162.4M",
            "30 bps",
            "≈ $487K",
            "≈ $101K",
            "$340K",
            "≈ $46K",
        ],
    }
)

RISK_DF = pd.DataFrame(
    {
        "Risk": [
            "Engineering Delays",
            "Merchant Resistance",
            "Competition",
            "Partner Dependency",
            "Enterprise Adoption",
        ],
        "Impact": ["High", "High", "Medium", "High", "Medium"],
        "Mitigation": [
            "Phased Development",
            "Gradual Rollout",
            "Differentiate Platform",
            "Partner Negotiation",
            "Pilot Program",
        ],
    }
)

TIMELINE_DF = pd.DataFrame(
    {
        "Phase": ["Months 1-2", "Months 3-4", "Months 5-6", "Months 7-12"],
        "Activity": [
            "Planning & Partner Negotiation",
            "Platform Development",
            "Pilot Deployment",
            "Full Commercial Rollout",
        ],
    }
)

SECTIONS = [
    "Full Dashboard",
    "Executive Summary",
    "Strategic Options",
    "Financial Projection",
    "Risks & Timeline",
    "Vendelo Strategy",
    "AI Methodology",
]


# ---------------------------------------------------------------------------
# UI helpers
# ---------------------------------------------------------------------------
def metric_card(title: str, value: str) -> None:
    st.markdown(
        f"""
<div class="metric-card">
    <div class="metric-title">{title}</div>
    <div class="metric-value">{value}</div>
</div>
""",
        unsafe_allow_html=True,
    )


def section_box(content: str) -> None:
    st.markdown(
        f'<div class="section-box">{content}</div>',
        unsafe_allow_html=True,
    )


def loss_gauge() -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=-310,
            number={"suffix": "K"},
            title={"text": "Quarterly Loss ($)"},
            gauge={
                "axis": {"range": [-400, 100]},
                "bar": {"color": "crimson"},
                "steps": [
                    {"range": [-400, -150], "color": "#F8BBD0"},
                    {"range": [-150, 0], "color": "#FFF59D"},
                    {"range": [0, 100], "color": "#C8E6C9"},
                ],
            },
        )
    )
    fig.update_layout(height=320)
    return fig


def strategy_radar_chart() -> go.Figure:
    fig = go.Figure()
    for name, values in RADAR_PATHS.items():
        fig.add_trace(
            go.Scatterpolar(
                r=values,
                theta=RADAR_CATEGORIES,
                fill="toself",
                name=name,
            )
        )
    fig.update_layout(
        polar={"radialaxis": {"visible": True, "range": [0, 5]}},
        height=600,
        showlegend=True,
    )
    return fig


def tpv_growth_chart() -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=["Current TPV", "Enterprise Pipeline", "Projected TPV"],
            y=[73.4, 89.0, 162.4],
            text=["73.4M", "89M", "162.4M"],
            textposition="outside",
        )
    )
    fig.update_layout(
        yaxis_title="Million USD",
        height=450,
        title="Growth in Annual TPV",
    )
    return fig


def financial_outcome_chart() -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=[
                "Gross Revenue",
                "Processing Costs",
                "Engineering CAPEX",
                "Contribution Profit",
            ],
            y=[487.2, 101, 340, 46.2],
            text=["487K", "101K", "340K", "46K"],
            textposition="outside",
        )
    )
    fig.update_layout(yaxis_title="USD (Thousands)", height=450)
    return fig


def contribution_pie_chart() -> go.Figure:
    fig = go.Figure(
        data=[
            go.Pie(
                labels=["Processing Costs", "Engineering", "Contribution Profit"],
                values=[101, 340, 46],
                hole=0.55,
            )
        ]
    )
    fig.update_layout(height=350)
    return fig


def timeline_chart() -> go.Figure:
    fig = go.Figure(
        go.Scatter(
            x=[1, 2, 3, 4],
            y=[1, 1, 1, 1],
            mode="lines+markers+text",
            text=["Planning", "Development", "Pilot", "Rollout"],
            textposition="top center",
        )
    )
    fig.update_layout(
        height=250,
        xaxis={
            "tickvals": [1, 2, 3, 4],
            "ticktext": ["M1-2", "M3-4", "M5-6", "M7-12"],
        },
        yaxis={"visible": False},
        showlegend=False,
    )
    return fig


def show_section(section_name: str) -> bool:
    return st.session_state.section in (section_name, "Full Dashboard")


# ---------------------------------------------------------------------------
# Section renderers
# ---------------------------------------------------------------------------
def render_header() -> None:
    st.title("🇦🇷 Argentina Installment Payments Strategy")
    st.caption("Executive Strategy Dashboard")
    st.markdown("Prepared by **Subhakar Polyipalli**")
    st.divider()


def render_executive_summary() -> None:
    st.subheader("Executive Overview")

    cols = st.columns(4)
    metrics = [
        ("Investment", "$340K"),
        ("Implementation", "6 Months"),
        ("Enterprise Pipeline", "$89M"),
        ("Recommendation", "Path C"),
    ]
    for col, (title, value) in zip(cols, metrics):
        with col:
            metric_card(title, value)

    st.markdown(
        """
<div class="green-box">
<h3>✅ Recommended Strategy</h3>
<h4>Native Installment Orchestration</h4>
<p>Supported by a Transparent Pass-through Pricing Model</p>
<p>
This strategy directly addresses Yuno's structural profitability challenge
while preserving routing flexibility, retaining strategic enterprise merchants,
and enabling long-term sustainable growth.
</p>
</div>
""",
        unsafe_allow_html=True,
    )

    st.subheader("Business Snapshot")
    left, right = st.columns([1.4, 1])

    with left:
        section_box(
            """
<h4>Current Situation</h4>
<p>
Yuno's Argentina business is experiencing strong market demand for installment
payments, but the existing pricing model requires the company to absorb
financing costs imposed by acquiring partners.
</p>
<p>
As transaction volume increases, profitability deteriorates, creating
structurally negative unit economics.
</p>
<p>
The strategic objective is to restore sustainable profitability without
sacrificing market share or long-term competitive positioning.
</p>
"""
        )

    with right:
        st.plotly_chart(loss_gauge(), use_container_width=True)

    st.subheader("Strategic Objective")
    st.info(
        """
**Goal**

Transform Yuno's Argentina installment payments business from structurally
loss-making operations into a scalable, profitable, and independent payment
orchestration platform while protecting merchant relationships and supporting
future enterprise growth.
"""
    )


def render_strategic_options() -> None:
    st.header("📊 Strategic Options Evaluation")
    st.write(
        """
Each strategic alternative was evaluated across four key decision criteria
that directly influence Yuno's long-term success in Argentina.

- Profitability
- Long-Term Growth
- Strategic Flexibility
- Implementation Risk
"""
    )

    st.dataframe(STRATEGY_DF, use_container_width=True)

    st.subheader("Decision Matrix")
    st.dataframe(SCORE_DF, use_container_width=True)

    st.subheader("Comparative Radar Chart")
    st.plotly_chart(strategy_radar_chart(), use_container_width=True)

    st.subheader("Executive Assessment")
    left, right = st.columns([1.2, 1])

    with left:
        st.success(
            """
### ✅ Why Path C?

Path C delivers the strongest overall balance between profitability,
scalability, merchant retention, and long-term strategic independence.

Unlike the alternative strategies, it addresses the structural cause of
negative installment economics rather than simply reducing short-term losses.
"""
        )

    with right:
        st.warning(
            """
### Key Trade-offs

✔ Highest Upfront Investment

✔ Six-Month Development Timeline

✔ Execution Risk

However,

✔ Protects Vendelo

✔ Unlocks $89M Pipeline

✔ Preserves Routing Flexibility

✔ Builds Long-Term Profitability
"""
        )

    st.subheader("Summary of Strategic Alternatives")
    c1, c2 = st.columns(2)

    with c1:
        st.error(
            """
### ❌ Path A — Raise Merchant Pricing

**Decision:** Reject

Higher margins but significant merchant churn risk and no structural solution.
"""
        )
        st.error(
            """
### ❌ Path B — Exclusive Partnership

**Decision:** Reject

Immediate savings but creates vendor lock-in and reduces routing flexibility.
"""
        )

    with c2:
        st.success(
            """
### ✅ Path C — Native Installment Orchestration

**Decision:** Recommended

Long-term sustainable economics, merchant retention, future growth,
and platform independence.
"""
        )
        st.error(
            """
### ❌ Path D — Exit Installments

**Decision:** Reject

Improves short-term margins but sacrifices Argentina's largest growth opportunity.
"""
        )


def render_financial_projection() -> None:
    st.header("💰 12-Month Financial Projection")
    st.write(
        """
The financial projection is based on the assumptions outlined in the strategy
report and illustrates the expected business impact after successful
implementation of Native Installment Orchestration.
"""
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Current TPV", "$73.4M")
    k2.metric("Projected TPV", "$162.4M", "+121%")
    k3.metric("Gross Revenue", "≈ $487K")
    k4.metric("Contribution Profit", "≈ $46K")

    st.subheader("Projected Total Payment Volume Growth")
    st.plotly_chart(tpv_growth_chart(), use_container_width=True)

    st.subheader("Projected Financial Outcome")
    st.plotly_chart(financial_outcome_chart(), use_container_width=True)

    st.subheader("Financial Assumptions")
    st.dataframe(FINANCIAL_TABLE, use_container_width=True)

    st.subheader("Contribution Analysis")
    left, right = st.columns([1.3, 1])

    with left:
        st.info(
            """
### Key Assumptions

- Existing merchants are retained.
- Vendelo remains onboard.
- Three enterprise opportunities are converted.
- Native Installment Orchestration launches in six months.
- Pass-through pricing reduces financing exposure.
- Engineering investment is treated as Year-1 CAPEX.
"""
        )

    with right:
        st.plotly_chart(contribution_pie_chart(), use_container_width=True)

    st.subheader("Financial Interpretation")
    st.success(
        """
### Key Takeaways

• Native Installment Orchestration requires a **$340K** one-time engineering investment.

• Successful deployment expands annual TPV from **$73.4M** to approximately **$162.4M**.

• The strategy unlocks approximately **$89M** of enterprise payment volume.

• Contribution profitability becomes positive after implementation while
strengthening long-term unit economics.

• Although the first year includes significant implementation costs, the
investment establishes a scalable operating model for future growth.
"""
    )


def render_risks_and_timeline() -> None:
    st.header("⚠️ Risk Assessment")
    st.dataframe(RISK_DF, use_container_width=True)
    st.success(
        """
**Overall Risk Assessment**

Although implementation carries execution risk, the identified risks are
manageable through phased delivery, partner negotiations, and pilot deployment.
"""
    )

    st.header("📅 Implementation Timeline")
    st.table(TIMELINE_DF)
    st.plotly_chart(timeline_chart(), use_container_width=True)


def render_vendelo_strategy() -> None:
    st.header("🤝 Vendelo Renewal Strategy")

    c1, c2, c3 = st.columns(3)
    c1.metric("Transition Pricing", "29.5 bps")
    c2.metric("Long-Term Model", "Pass-through")
    c3.metric("Recommendation", "Renew")

    st.info(
        """
### Strategy

✔ Renew immediately

✔ Protect $47M TPV

✔ Transition after platform launch

✔ Sustainable pricing

✔ Clear walkaway point
"""
    )


def render_ai_methodology() -> None:
    st.header("🤖 AI Prompting Strategy")

    with st.expander("View AI Workflow"):
        st.markdown(
            """
### AI was used for

- Problem Analysis
- Strategy Comparison
- Financial Modeling
- Risk Assessment
- Executive Report Writing

---

### Human Decisions

- Final Recommendation
- Strategic Trade-offs
- Commercial Decisions
- Business Judgement

AI acted as a decision-support tool, not the decision maker.
"""
        )


def render_final_recommendation() -> None:
    st.header("✅ Final Recommendation")
    st.success(
        """
### Path C – Native Installment Orchestration

✔ Solve structural profitability

✔ Retain Vendelo

✔ Capture $89M Pipeline

✔ Preserve routing flexibility

✔ Build long-term sustainable unit economics

**Recommended Strategy for Argentina**
"""
    )

    st.caption(
        """
Prepared by Subhakar Polyipalli · Executive Strategy Dashboard · Yuno AI Strategy Challenge
"""
    )


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
st.sidebar.title("🇦🇷 Strategy Dashboard")
st.sidebar.markdown("---")

if "section" not in st.session_state:
    st.session_state.section = "Full Dashboard"

st.sidebar.markdown("**Navigation**")
selected = st.sidebar.radio(
    "Go to section",
    SECTIONS,
    index=SECTIONS.index(st.session_state.section),
    label_visibility="collapsed",
)
st.session_state.section = selected

st.sidebar.markdown("---")
st.sidebar.success(
    """
**Recommendation**

✅ Path C

Native Installment Orchestration
"""
)

# ---------------------------------------------------------------------------
# Main layout
# ---------------------------------------------------------------------------
render_header()

if show_section("Executive Summary"):
    render_executive_summary()
    if st.session_state.section != "Full Dashboard":
        st.stop()

if show_section("Strategic Options"):
    st.divider()
    render_strategic_options()
    if st.session_state.section != "Full Dashboard":
        st.stop()

if show_section("Financial Projection"):
    st.divider()
    render_financial_projection()
    if st.session_state.section != "Full Dashboard":
        st.stop()

if show_section("Risks & Timeline"):
    st.divider()
    render_risks_and_timeline()
    if st.session_state.section != "Full Dashboard":
        st.stop()

if show_section("Vendelo Strategy"):
    st.divider()
    render_vendelo_strategy()
    if st.session_state.section != "Full Dashboard":
        st.stop()

if show_section("AI Methodology"):
    st.divider()
    render_ai_methodology()
    if st.session_state.section != "Full Dashboard":
        st.stop()

if st.session_state.section == "Full Dashboard":
    st.divider()
    render_final_recommendation()
