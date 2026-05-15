import streamlit as st
import pandas as pd
import altair as alt
from constants import (
    CPI_DATA,
    USER_CATEGORIES,
    HEADLINE_CPI_INFLATION,
    DATA_PERIOD,
    DATA_SOURCE,
)

st.set_page_config(page_title="Personal Inflation Calculator", layout="centered")

st.title("Personal Inflation Calculator")
st.write(
    "Enter your approximate monthly spending in each category to see how "
    "inflation is hitting **your** household vs. the national average."
)

# ── Input form ──────────────────────────────────────────────────────────────
with st.form("spending_form"):
    st.subheader("Monthly spending (₹)")
    user_spend: dict[str, float] = {}
    for cat in USER_CATEGORIES:
        val = st.number_input(
            label=cat["label"],
            min_value=0.0,
            value=0.0,
            step=100.0,
            help=cat["helper"],
            key=cat["key"],
        )
        user_spend[cat["key"]] = val

    submitted = st.form_submit_button("Calculate my inflation rate")

# ── Calculation ──────────────────────────────────────────────────────────────
if submitted:
    total_spend = sum(user_spend.values())

    if total_spend == 0:
        st.warning(
            "Please enter spending in at least one category to calculate your "
            "personal inflation rate."
        )
        st.stop()

    # Aggregate user spend by COICOP division (multiple categories may share one)
    division_spend: dict[str, float] = {}
    for cat in USER_CATEGORIES:
        div = cat["maps_to"]
        division_spend[div] = division_spend.get(div, 0.0) + user_spend[cat["key"]]

    # Personal inflation = Σ (user_share_of_division × division_yoy_inflation)
    personal_inflation = 0.0
    for div, spend in division_spend.items():
        share = spend / total_spend
        personal_inflation += share * CPI_DATA[div]["yoy_inflation"]

    # ── Key metrics ─────────────────────────────────────────────────────────
    st.divider()
    col1, col2, col3 = st.columns(3)
    col1.metric(
        "Your personal inflation",
        f"{personal_inflation:.2f}%",
        delta=f"{personal_inflation - HEADLINE_CPI_INFLATION:+.2f}% vs official",
        delta_color="inverse",
    )
    col2.metric("Official headline CPI", f"{HEADLINE_CPI_INFLATION:.2f}%")
    col3.metric("Your total monthly spend", f"₹{total_spend:,.0f}")

    # ── Prose explanation ────────────────────────────────────────────────────
    # Find the division with the biggest contribution gap
    biggest_div_key = max(
        division_spend,
        key=lambda d: (division_spend[d] / total_spend) * CPI_DATA[d]["yoy_inflation"],
    )
    biggest_div = CPI_DATA[biggest_div_key]
    biggest_user_pct = (division_spend[biggest_div_key] / total_spend) * 100

    if personal_inflation > HEADLINE_CPI_INFLATION:
        direction = "above"
        reason_verb = "pushing"
    elif personal_inflation < HEADLINE_CPI_INFLATION:
        direction = "below"
        reason_verb = "keeping"
    else:
        direction = "exactly at"
        reason_verb = "keeping"

    st.info(
        f"Your personal inflation is **{direction} the national average**: "
        f"you allocate **{biggest_user_pct:.1f}%** of your spending to "
        f"**{biggest_div['label']}** (currently inflating at "
        f"**{biggest_div['yoy_inflation']:.2f}%**), "
        f"which is {reason_verb} your rate {'higher' if direction == 'above' else 'lower' if direction == 'below' else 'in line'}."
    )

    # ── Bar chart: user spend mix vs official CPI weights ───────────────────
    st.subheader("Your spending mix vs. official CPI basket weights")
    st.caption(
        "Each bar compares the share of your spending in a category against "
        "the share that category holds in the official CPI basket."
    )

    chart_rows = []
    for div_key, div_data in CPI_DATA.items():
        user_pct = (division_spend.get(div_key, 0.0) / total_spend) * 100
        official_pct = div_data["weight"]
        chart_rows.append(
            {"Category": div_data["label"], "Type": "Your spending", "Share (%)": user_pct}
        )
        chart_rows.append(
            {"Category": div_data["label"], "Type": "Official CPI weight", "Share (%)": official_pct}
        )

    chart_df = pd.DataFrame(chart_rows)

    chart = (
        alt.Chart(chart_df)
        .mark_bar()
        .encode(
            y=alt.Y("Category:N", sort="-x", title=None),
            x=alt.X("Share (%):Q", title="Share of total (%)"),
            color=alt.Color(
                "Type:N",
                scale=alt.Scale(range=["#1f77b4", "#ff7f0e"]),
                legend=alt.Legend(orient="bottom"),
            ),
            yOffset="Type:N",
            tooltip=["Category", "Type", alt.Tooltip("Share (%):Q", format=".1f")],
        )
        .properties(height=420)
    )

    st.altair_chart(chart, use_container_width=True)

    # ── Detailed breakdown table ─────────────────────────────────────────────
    with st.expander("See full breakdown by COICOP division"):
        rows = []
        for div_key, div_data in CPI_DATA.items():
            spend = division_spend.get(div_key, 0.0)
            share = (spend / total_spend) * 100
            contrib = share / 100 * div_data["yoy_inflation"]
            rows.append(
                {
                    "Category": div_data["label"],
                    "Your spend (₹)": f"₹{spend:,.0f}",
                    "Your share (%)": f"{share:.1f}%",
                    "Inflation rate (%)": f"{div_data['yoy_inflation']:.2f}%",
                    "Contribution to your rate": f"{contrib:.2f}pp",
                }
            )
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

# ── Footer ───────────────────────────────────────────────────────────────────
st.divider()
st.caption(f"Data period: {DATA_PERIOD} · Source: {DATA_SOURCE}")
