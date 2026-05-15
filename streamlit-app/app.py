import streamlit as st
import pandas as pd
import altair as alt
from constants import (
    CPI_DATA,
    USER_CATEGORIES,
    HEADLINE_CPI_INFLATION,
    DATA_PERIOD,
    DATA_SOURCE,
    QUINTILE_THRESHOLDS,
    NATIONAL_FOOD_SHARE,
)

st.set_page_config(page_title="Inflation Meter", layout="centered")

# ── Helpers ───────────────────────────────────────────────────────────────────

def compute_inflation(spend_by_key: dict[str, float]) -> tuple[float, float, dict[str, float]]:
    """Return (personal_inflation, total_spend, division_spend)."""
    total = sum(spend_by_key.values())
    if total == 0:
        return 0.0, 0.0, {}
    division: dict[str, float] = {}
    for cat in USER_CATEGORIES:
        div = cat["maps_to"]
        division[div] = division.get(div, 0.0) + spend_by_key[cat["key"]]
    rate = sum(
        (s / total) * CPI_DATA[div]["yoy_inflation"]
        for div, s in division.items()
    )
    return rate, total, division


def biggest_driver(division_spend: dict[str, float], total: float) -> tuple[str, dict]:
    active = {d: s for d, s in division_spend.items() if s > 0}
    if not active:
        return "", {}
    key = max(active, key=lambda d: (active[d] / total) * CPI_DATA[d]["yoy_inflation"])
    return key, CPI_DATA[key]


# ── Header ────────────────────────────────────────────────────────────────────
st.title("Inflation Meter")
st.write(
    "Find out how inflation is hitting **your** household vs. the national average, "
    "based on how you actually spend."
)

# ── Input mode toggle ─────────────────────────────────────────────────────────
input_mode = st.radio(
    "How would you like to enter your spending?",
    options=["Pick spending ranges", "Enter exact monthly amounts (₹)"],
    horizontal=True,
)
use_ranges = input_mode == "Pick spending ranges"

# ── Input form ────────────────────────────────────────────────────────────────
with st.form("spending_form"):
    st.subheader("Monthly spending" + (" ranges" if use_ranges else " (₹)"))

    if use_ranges:
        st.caption(
            "Select the band that best describes your typical monthly spending. "
            "We use the midpoint of each band for the calculation."
        )
    else:
        st.caption(
            "Enter your approximate monthly spend. "
            "Leave blank (or 0) for categories that don't apply."
        )

    raw_spend: dict[str, float] = {}

    for cat in USER_CATEGORIES:
        if use_ranges:
            range_labels = [r["label"] for r in cat["ranges"]]
            selected_label = st.selectbox(
                label=cat["label"],
                options=range_labels,
                index=0,
                key=f"range_{cat['key']}",
            )
            st.markdown(
                f'<p style="font-size:0.72rem;color:#888;margin-top:-0.6rem;margin-bottom:0.9rem;line-height:1.4">{cat["helper"]}</p>',
                unsafe_allow_html=True,
            )
            midpoint = next(
                r["midpoint"] for r in cat["ranges"] if r["label"] == selected_label
            )
            raw_spend[cat["key"]] = float(midpoint)
        else:
            val = st.number_input(
                label=cat["label"],
                min_value=0.0,
                value=0.0,
                step=100.0,
                key=f"exact_{cat['key']}",
            )
            st.markdown(
                f'<p style="font-size:0.72rem;color:#888;margin-top:-0.6rem;margin-bottom:0.9rem;line-height:1.4">{cat["helper"]}</p>',
                unsafe_allow_html=True,
            )
            raw_spend[cat["key"]] = val

    submitted = st.form_submit_button("Calculate my inflation rate", type="primary")

# ── On submit: persist results in session state ───────────────────────────────
if submitted:
    total = sum(raw_spend.values())
    if total == 0:
        st.warning(
            "Please select at least one spending category (or enter a non-zero amount) "
            "to calculate your personal inflation rate."
        )
        st.stop()
    rate, total_spend, div_spend = compute_inflation(raw_spend)
    st.session_state["results"] = {
        "user_spend": raw_spend.copy(),
        "total_spend": total_spend,
        "division_spend": div_spend,
        "personal_inflation": rate,
    }

# ── Results ───────────────────────────────────────────────────────────────────
if "results" in st.session_state:
    res = st.session_state["results"]
    user_spend = res["user_spend"]
    total_spend = res["total_spend"]
    division_spend = res["division_spend"]
    personal_inflation = res["personal_inflation"]
    gap = personal_inflation - HEADLINE_CPI_INFLATION

    # Key metrics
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

    # ── Households like yours ────────────────────────────────────────────────
    quintile = next(q for q in QUINTILE_THRESHOLDS if total_spend <= q["max"])

    user_food_share = (
        (division_spend.get("food_and_beverages", 0) + division_spend.get("restaurants_accommodation", 0))
        / total_spend * 100
    )
    food_gap = user_food_share - NATIONAL_FOOD_SHARE
    if food_gap > 5:
        food_note = f"your food + dining share ({user_food_share:.0f}%) is notably higher than the national basket ({NATIONAL_FOOD_SHARE:.0f}%)"
    elif food_gap < -5:
        food_note = f"your food + dining share ({user_food_share:.0f}%) is notably lower than the national basket ({NATIONAL_FOOD_SHARE:.0f}%)"
    else:
        food_note = f"your food + dining share ({user_food_share:.0f}%) is close to the national basket ({NATIONAL_FOOD_SHARE:.0f}%)"

    st.caption(
        f"📊 **Households like yours** — your ₹{total_spend:,.0f} monthly basket is roughly in the "
        f"**{quintile['ordinal']}** of Indian households by spending level. "
        f"{quintile['context']} In your case, {food_note}. "
        f"*(Based on HCES 2022–23, indicative for a ~4-person household)*"
    )

    # Prose explanation
    driver_key, driver_div = biggest_driver(division_spend, total_spend)
    driver_pct = (division_spend.get(driver_key, 0) / total_spend) * 100 if driver_key else 0

    if gap > 0.05:
        direction = "above the national average"
        driver_phrase = "pushing your rate higher"
    elif gap < -0.05:
        direction = "below the national average"
        driver_phrase = "keeping your rate lower"
    else:
        direction = "in line with the national average"
        driver_phrase = "the biggest single driver"

    if driver_key:
        st.info(
            f"Your personal inflation is **{direction}**: "
            f"you allocate **{driver_pct:.1f}%** of your spending to "
            f"**{driver_div['label']}** (inflating at "
            f"**{driver_div['yoy_inflation']:.2f}%** year-on-year), "
            f"which is {driver_phrase}."
        )

    # Bar chart
    st.subheader("Your spending mix vs. official CPI basket weights")
    st.caption(
        "Each row compares the share of your spending in a category against "
        "the share that category holds in the official CPI basket."
    )

    chart_rows = []
    for div_key, div_data in CPI_DATA.items():
        user_pct = (division_spend.get(div_key, 0.0) / total_spend) * 100
        official_pct = div_data["weight"]
        chart_rows.append({"Category": div_data["label"], "Type": "Your spending", "Share (%)": user_pct})
        chart_rows.append({"Category": div_data["label"], "Type": "Official CPI weight", "Share (%)": official_pct})

    chart = (
        alt.Chart(pd.DataFrame(chart_rows))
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

    # Detailed breakdown
    with st.expander("See full breakdown by COICOP division"):
        rows = []
        for div_key, div_data in CPI_DATA.items():
            spend = division_spend.get(div_key, 0.0)
            share = (spend / total_spend) * 100
            contrib = share / 100 * div_data["yoy_inflation"]
            rows.append({
                "Category": div_data["label"],
                "Your spend (₹)": f"₹{spend:,.0f}",
                "Your share (%)": f"{share:.1f}%",
                "Inflation rate (%)": f"{div_data['yoy_inflation']:.2f}%",
                "Contribution to your rate": f"{contrib:.2f}pp",
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    # ── What-if sensitivity panel ─────────────────────────────────────────────
    st.divider()
    st.subheader("What if I change one category?")
    st.caption(
        "Pick a category and drag the slider to see how a change in spending "
        "shifts your personal inflation rate."
    )

    cat_options = {cat["label"]: cat for cat in USER_CATEGORIES}
    selected_cat_label = st.selectbox(
        "Choose a category to adjust",
        options=list(cat_options.keys()),
        index=0,
        key="sensitivity_cat",
    )
    selected_cat = cat_options[selected_cat_label]
    cat_key = selected_cat["key"]
    current_cat_spend = user_spend.get(cat_key, 0.0)

    # Slider max: largest range midpoint for this category × 1.5, floored at ₹10,000
    cat_max_midpoint = max(r["midpoint"] for r in selected_cat["ranges"])
    slider_max = max(int(cat_max_midpoint * 1.5), 10_000, int(current_cat_spend * 2))
    slider_max = (slider_max // 500) * 500  # round to nearest 500

    step = 500 if slider_max <= 50_000 else 1_000

    new_cat_spend = st.slider(
        f"Monthly spending on {selected_cat_label} (₹)",
        min_value=0,
        max_value=slider_max,
        value=int(current_cat_spend),
        step=step,
        format="₹%d",
        key="sensitivity_slider",
    )

    # Recompute with adjusted spend
    adjusted_spend = {**user_spend, cat_key: float(new_cat_spend)}
    new_rate, new_total, _ = compute_inflation(adjusted_spend)
    rate_delta = new_rate - personal_inflation
    spend_delta = new_cat_spend - current_cat_spend

    s_col1, s_col2, s_col3 = st.columns(3)
    s_col1.metric(
        "Adjusted inflation rate",
        f"{new_rate:.2f}%",
        delta=f"{rate_delta:+.2f}pp vs your current rate",
        delta_color="inverse",
    )
    s_col2.metric(
        "Adjusted monthly spend",
        f"₹{new_total:,.0f}",
        delta=f"₹{spend_delta:+,.0f}",
        delta_color="off",
    )
    s_col3.metric(
        "vs official CPI",
        f"{new_rate - HEADLINE_CPI_INFLATION:+.2f}%",
        delta=f"{rate_delta:+.2f}pp shift",
        delta_color="inverse",
    )

    if abs(rate_delta) < 0.01:
        st.caption("No meaningful change at this spending level.")
    elif rate_delta > 0:
        st.caption(
            f"Spending ₹{abs(spend_delta):,.0f} {'more' if spend_delta > 0 else 'less'} on "
            f"{selected_cat_label} would push your personal inflation rate up by **{rate_delta:.2f}pp**."
        )
    else:
        st.caption(
            f"Spending ₹{abs(spend_delta):,.0f} {'more' if spend_delta > 0 else 'less'} on "
            f"{selected_cat_label} would bring your personal inflation rate down by **{abs(rate_delta):.2f}pp**."
        )

    # ── Share card ────────────────────────────────────────────────────────────
    st.divider()
    st.subheader("Share your result")

    if gap > 0.05:
        gap_phrase = f"+{gap:.2f}% higher than"
    elif gap < -0.05:
        gap_phrase = f"{gap:.2f}% lower than"
    else:
        gap_phrase = "essentially in line with"

    top_cats = sorted(
        [(cat["label"], user_spend[cat["key"]]) for cat in USER_CATEGORIES if user_spend[cat["key"]] > 0],
        key=lambda x: -x[1],
    )[:3]
    top_cats_str = ", ".join(label for label, _ in top_cats)

    share_text = (
        f"My personal inflation rate is {personal_inflation:.2f}% — "
        f"{gap_phrase} India's official CPI of {HEADLINE_CPI_INFLATION:.2f}%.\n\n"
        f"My biggest spending categories: {top_cats_str}.\n\n"
        f"The biggest driver is {driver_div.get('label', '')} "
        f"(inflating at {driver_div.get('yoy_inflation', 0):.2f}% YoY).\n\n"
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
