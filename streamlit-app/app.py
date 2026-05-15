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
    "Find out how inflation is hitting **your** household vs. the national average, "
    "based on how you actually spend."
)

# ── Input mode toggle (outside form so it can trigger re-render) ─────────────
input_mode = st.radio(
    "How would you like to enter your spending?",
    options=["Pick spending ranges", "Enter exact monthly amounts (₹)"],
    horizontal=True,
)
use_ranges = input_mode == "Pick spending ranges"

# ── Input form ───────────────────────────────────────────────────────────────
with st.form("spending_form"):
    st.subheader("Monthly spending" + (" ranges" if use_ranges else " (₹)"))

    if use_ranges:
        st.caption(
            "Select the band that best describes your typical monthly spending. "
            "We use the midpoint of each band for the calculation."
        )
    else:
        st.caption(
            "Enter your approximate monthly spend in each category. "
            "Leave blank (or 0) for categories that don't apply."
        )

    user_spend: dict[str, float] = {}

    for cat in USER_CATEGORIES:
        if use_ranges:
            range_labels = [r["label"] for r in cat["ranges"]]
            selected_label = st.selectbox(
                label=cat["label"],
                options=range_labels,
                index=0,
                help=cat["helper"],
                key=f"range_{cat['key']}",
            )
            midpoint = next(
                r["midpoint"]
                for r in cat["ranges"]
                if r["label"] == selected_label
            )
            user_spend[cat["key"]] = float(midpoint)
        else:
            val = st.number_input(
                label=cat["label"],
                min_value=0.0,
                value=0.0,
                step=100.0,
                help=cat["helper"],
                key=f"exact_{cat['key']}",
            )
            user_spend[cat["key"]] = val

    submitted = st.form_submit_button("Calculate my inflation rate", type="primary")

# ── Calculation ───────────────────────────────────────────────────────────────
if submitted:
    total_spend = sum(user_spend.values())

    if total_spend == 0:
        st.warning(
            "Please select at least one spending category (or enter a non-zero amount) "
            "to calculate your personal inflation rate."
        )
        st.stop()

    # Aggregate spend by COICOP division (multiple categories can share one)
    division_spend: dict[str, float] = {}
    for cat in USER_CATEGORIES:
        div = cat["maps_to"]
        division_spend[div] = division_spend.get(div, 0.0) + user_spend[cat["key"]]

    # Personal inflation = Σ (user_share_of_division × division_yoy_inflation)
    personal_inflation = 0.0
    for div, spend in division_spend.items():
        share = spend / total_spend
        personal_inflation += share * CPI_DATA[div]["yoy_inflation"]

    gap = personal_inflation - HEADLINE_CPI_INFLATION

    # ── Key metrics ──────────────────────────────────────────────────────────
    st.divider()
    col1, col2, col3 = st.columns(3)
    col1.metric(
        "Your personal inflation",
        f"{personal_inflation:.2f}%",
        delta=f"{gap:+.2f}% vs official",
        delta_color="inverse",
    )
    col2.metric("Official headline CPI", f"{HEADLINE_CPI_INFLATION:.2f}%")
    col3.metric("Your total monthly spend", f"₹{total_spend:,.0f}")

    # ── Prose explanation ────────────────────────────────────────────────────
    active_divisions = {d: s for d, s in division_spend.items() if s > 0}
    biggest_div_key = max(
        active_divisions,
        key=lambda d: (active_divisions[d] / total_spend) * CPI_DATA[d]["yoy_inflation"],
    )
    biggest_div = CPI_DATA[biggest_div_key]
    biggest_user_pct = (division_spend[biggest_div_key] / total_spend) * 100

    if gap > 0.05:
        direction = "above the national average"
        driver_phrase = "pushing your rate higher"
    elif gap < -0.05:
        direction = "below the national average"
        driver_phrase = "keeping your rate lower"
    else:
        direction = "in line with the national average"
        driver_phrase = "the biggest single driver"

    st.info(
        f"Your personal inflation is **{direction}**: "
        f"you allocate **{biggest_user_pct:.1f}%** of your spending to "
        f"**{biggest_div['label']}** (inflating at "
        f"**{biggest_div['yoy_inflation']:.2f}%** year-on-year), "
        f"which is {driver_phrase}."
    )

    # ── Bar chart ────────────────────────────────────────────────────────────
    st.subheader("Your spending mix vs. official CPI basket weights")
    st.caption(
        "Each row compares the share of your spending in a category against "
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

    # ── Share card ───────────────────────────────────────────────────────────
    st.divider()
    st.subheader("Share your result")

    gap_sign = "+" if gap >= 0 else ""
    gap_word = "higher" if gap > 0.05 else "lower" if gap < -0.05 else "in line with"

    top_cats = sorted(
        [(cat["label"], user_spend[cat["key"]]) for cat in USER_CATEGORIES if user_spend[cat["key"]] > 0],
        key=lambda x: -x[1],
    )[:3]
    top_cats_str = ", ".join(label for label, _ in top_cats)

    share_text = (
        f"My personal inflation rate is {personal_inflation:.2f}% — "
        f"{gap_sign}{gap:.2f}% {gap_word} India's official CPI of {HEADLINE_CPI_INFLATION:.2f}%.\n\n"
        f"My biggest spending categories: {top_cats_str}.\n\n"
        f"The biggest driver is {biggest_div['label']} "
        f"(inflating at {biggest_div['yoy_inflation']:.2f}% YoY).\n\n"
        f"Source: {DATA_SOURCE}"
    )

    st.text_area(
        label="Copy and paste this anywhere:",
        value=share_text,
        height=160,
        help="Select all text and copy (Ctrl+A, Ctrl+C / Cmd+A, Cmd+C)",
    )

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.caption(f"Data period: {DATA_PERIOD} · Source: {DATA_SOURCE}")
