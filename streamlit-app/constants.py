"""
India CPI 2024 series constants (Base 2024=100, COICOP 2018 framework)

Source: MoSPI
- Inflation rates: Press Release dated 12 May 2026 (April 2026 data, Provisional)
- Division weights: Launch documentation dated 12 February 2026, derived from HCES 2023-24

All values are All India Combined (rural + urban). Sector: Combined.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MONTHLY UPDATE GUIDE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

When to update: MoSPI releases CPI data on around the 12th–13th of every
month. The press release covers the previous month's provisional figures.

Where to get the data:
  https://mospi.gov.in/web/mospi/press-releases/-/reports/view/templateOne/16301

Which table to use:
  "Statement 3: Inflation Rates (%) based on CPI (General) for All India
   Combined at Division Level"
  Use the YoY (%) column for the latest month.

What to change — three things only:
──────────────────────────────────────────────────────────────
1. The 12 `yoy_inflation` values inside CPI_DATA below.
   Map each division label to the correct row in Statement 3.

   COICOP division → Statement 3 row label
   ─────────────────────────────────────────
   food_and_beverages          → Food and non-alcoholic beverages
   paan_tobacco_intoxicants    → Alcoholic beverages, tobacco and narcotics
   clothing_footwear           → Clothing and footwear
   housing_utilities           → Housing, water, electricity, gas and other fuels
   furnishings_household       → Furnishings, household equipment and routine maintenance
   health                      → Health
   transport                   → Transport
   information_communication   → Information and communication
   recreation_culture          → Recreation, sport and culture
   education_services          → Education
   restaurants_accommodation   → Restaurants and accommodation services
   personal_care_misc          → Personal care and miscellaneous goods and services

2. HEADLINE_CPI_INFLATION (the All India Combined General CPI YoY %)
   — from the headline figure in the press release.

3. DATA_PERIOD and DATA_SOURCE strings (update month and release date).
──────────────────────────────────────────────────────────────
The division weights (CPI_DATA "weight" fields) and QUINTILE_THRESHOLDS
do NOT change monthly — update them only when MoSPI revises the CPI series
base year or releases a new HCES round (typically every 5+ years).
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

CPI_DATA = {
    "food_and_beverages": {
        "label": "Food and beverages",
        "weight": 36.753,
        "yoy_inflation": 4.01,
    },
    "paan_tobacco_intoxicants": {
        "label": "Paan, tobacco and intoxicants",
        "weight": 2.989,
        "yoy_inflation": 4.76,
    },
    "clothing_footwear": {
        "label": "Clothing and footwear",
        "weight": 6.383,
        "yoy_inflation": 2.80,
    },
    "housing_utilities": {
        "label": "Housing, water, electricity, gas, fuel",
        "weight": 17.665,
        "yoy_inflation": 1.71,
    },
    "furnishings_household": {
        "label": "Furnishings, household equipment, maintenance",
        "weight": 4.469,
        "yoy_inflation": 1.61,
    },
    "health": {
        "label": "Health",
        "weight": 6.100,
        "yoy_inflation": 1.64,
    },
    "transport": {
        "label": "Transport",
        "weight": 8.796,
        "yoy_inflation": -0.01,
    },
    "information_communication": {
        "label": "Information and communication",
        "weight": 3.609,
        "yoy_inflation": 0.50,
    },
    "recreation_culture": {
        "label": "Recreation, sport and culture",
        "weight": 1.516,
        "yoy_inflation": 2.11,
    },
    "education_services": {
        "label": "Education services",
        "weight": 3.333,
        "yoy_inflation": 3.15,
    },
    "restaurants_accommodation": {
        "label": "Restaurants and accommodation services",
        "weight": 3.348,
        "yoy_inflation": 4.20,
    },
    "personal_care_misc": {
        "label": "Personal care, social protection, miscellaneous",
        "weight": 5.038,
        "yoy_inflation": 17.66,
    },
}

USER_CATEGORIES = [
    {
        "key": "groceries",
        "label": "Groceries and home cooking",
        "helper": "Vegetables, dairy, staples, oil, packaged food, tea/coffee, drinks for home. Not restaurant meals (those go below).",
        "maps_to": "food_and_beverages",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹3,000", "midpoint": 1500},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000 – ₹15,000", "midpoint": 11000},
            {"label": "₹15,000+", "midpoint": 20000},
        ],
    },
    {
        "key": "eating_out",
        "label": "Eating out and food delivery",
        "helper": "Restaurants, cafes, food delivery (Zomato, Swiggy), hotel stays, catering. Include alcohol if it's part of a restaurant bill.",
        "maps_to": "restaurants_accommodation",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000+", "midpoint": 10000},
        ],
    },
    {
        "key": "alcohol_tobacco",
        "label": "Alcohol, tobacco, paan",
        "helper": "Alcohol or tobacco bought for home consumption. Skip if you don't drink or smoke.",
        "maps_to": "paan_tobacco_intoxicants",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000+", "midpoint": 10000},
        ],
    },
    {
        "key": "clothing",
        "label": "Clothing and footwear",
        "helper": "Clothes, shoes, accessories like belts and bags. Not jewelry — that goes under Personal Care below.",
        "maps_to": "clothing_footwear",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000+", "midpoint": 10000},
        ],
    },
    {
        "key": "housing",
        "label": "Housing (rent or EMI + utilities)",
        "helper": "Rent or home loan EMI, electricity, water, LPG cooking gas, home repairs and maintenance.",
        "maps_to": "housing_utilities",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹10,000", "midpoint": 5000},
            {"label": "₹10,000 – ₹25,000", "midpoint": 17500},
            {"label": "₹25,000 – ₹50,000", "midpoint": 37500},
            {"label": "₹50,000 – ₹1,00,000", "midpoint": 75000},
            {"label": "₹1,00,000+", "midpoint": 125000},
        ],
    },
    {
        "key": "household_items",
        "label": "Furniture, appliances, household items",
        "helper": "Furniture, appliances, cookware, cleaning supplies, domestic help wages. Average lumpy purchases across the year.",
        "maps_to": "furnishings_household",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000+", "midpoint": 10000},
        ],
    },
    {
        "key": "healthcare",
        "label": "Healthcare and medicines",
        "helper": "Doctor visits, medicines, diagnostic tests, dental care, health insurance premiums.",
        "maps_to": "health",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000+", "midpoint": 10000},
        ],
    },
    {
        "key": "transport",
        "label": "Daily commute and transport",
        "helper": "Fuel, cabs, autos, metro, bus, ride-hailing (Uber, Ola), airfare, vehicle maintenance.",
        "maps_to": "transport",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹2,000", "midpoint": 1000},
            {"label": "₹2,000 – ₹5,000", "midpoint": 3500},
            {"label": "₹5,000 – ₹10,000", "midpoint": 7500},
            {"label": "₹10,000+", "midpoint": 15000},
        ],
    },
    {
        "key": "internet_subscriptions",
        "label": "Internet, mobile, OTT subscriptions",
        "helper": "Mobile recharge, broadband, OTT (Netflix, Spotify, Prime), postal services.",
        "maps_to": "information_communication",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹500", "midpoint": 250},
            {"label": "₹500 – ₹1,000", "midpoint": 750},
            {"label": "₹1,000 – ₹2,000", "midpoint": 1500},
            {"label": "₹2,000+", "midpoint": 3000},
        ],
    },
    {
        "key": "recreation",
        "label": "Entertainment and recreation",
        "helper": "Movies, concerts, gym membership, hobbies, sports, leisure books, pet expenses.",
        "maps_to": "recreation_culture",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹7,000", "midpoint": 5000},
            {"label": "₹7,000+", "midpoint": 10000},
        ],
    },
    {
        "key": "education",
        "label": "Education and books",
        "helper": "School, college or coaching fees, online courses, textbooks, learning subscriptions.",
        "maps_to": "education_services",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹3,000", "midpoint": 1500},
            {"label": "₹3,000 – ₹10,000", "midpoint": 6500},
            {"label": "₹10,000 – ₹25,000", "midpoint": 17500},
            {"label": "₹25,000+", "midpoint": 35000},
        ],
    },
    {
        "key": "personal_care",
        "label": "Personal care, grooming, jewelry",
        "helper": "Salon, cosmetics, grooming products, jewelry (gold/silver), bank charges, life and general insurance. Jewelry inflation is high right now, average across the year.",
        "maps_to": "personal_care_misc",
        "ranges": [
            {"label": "₹0 — doesn't apply", "midpoint": 0},
            {"label": "₹1 – ₹1,000", "midpoint": 500},
            {"label": "₹1,000 – ₹3,000", "midpoint": 2000},
            {"label": "₹3,000 – ₹10,000", "midpoint": 6500},
            {"label": "₹10,000+", "midpoint": 15000},
        ],
    },
]

# Headline benchmark
HEADLINE_CPI_INFLATION = 3.48
DATA_PERIOD = "April 2026 (Provisional)"
DATA_SOURCE = "MoSPI Press Release, 12 May 2026 | CPI 2024 series (Base 2024=100)"

# Approximate household monthly expenditure quintile thresholds (₹/month).
# Derived from HCES 2023-24 (NSO), All India combined rural + urban
# (rural avg MPCE ₹4,122; urban avg MPCE ₹6,996), weighted ~65%/35%,
# scaled to an indicative 4.4-person household (NFHS-5 average).
# Treat as rough orientation — actual quintile membership varies by
# household size and geography.
# Note: CPI weights above are from HCES 2023-24; quintile thresholds
# also use HCES 2023-24. Consistent vintage throughout.
QUINTILE_THRESHOLDS = [
    {
        "label": "bottom fifth",
        "max": 11_000,
        "ordinal": "bottom 20%",
        "context": "At this spending level, food and basic necessities typically take up 55–65% of the household basket.",
    },
    {
        "label": "lower-middle fifth",
        "max": 16_000,
        "ordinal": "lower-middle 20%",
        "context": "Households here spend the majority on food and housing, with limited discretionary spend.",
    },
    {
        "label": "middle fifth",
        "max": 22_000,
        "ordinal": "middle 20%",
        "context": "A more diversified basket — food share starts to fall as services and transport spending rises.",
    },
    {
        "label": "upper-middle fifth",
        "max": 36_000,
        "ordinal": "upper-middle 20%",
        "context": "Higher shares of housing, transport, and services; food typically under 40% of total spend.",
    },
    {
        "label": "top fifth",
        "max": float("inf"),
        "ordinal": "top 20%",
        "context": "High discretionary and services spend; food share often below 30% of the household basket.",
    },
]

# National food + dining combined CPI weight (food_and_beverages + restaurants_accommodation)
NATIONAL_FOOD_SHARE = CPI_DATA["food_and_beverages"]["weight"] + CPI_DATA["restaurants_accommodation"]["weight"]
