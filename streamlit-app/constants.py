"""
India CPI 2024 series constants (Base 2024=100, COICOP 2018 framework)

Source: MoSPI
- Inflation rates: Press Release dated 12 May 2026 (April 2026 data, Provisional)
- Division weights: Launch documentation dated 12 February 2026, derived from HCES 2023-24

All values are All India Combined (rural + urban). Sector: Combined.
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
        "helper": "Vegetables, dairy, staples, packaged food bought for home",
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
        "helper": "Restaurants, cafes, Zomato, Swiggy, hotel stays",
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
        "helper": "Leave at ₹0 if not applicable",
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
        "helper": "Apparel, shoes, accessories (monthly average)",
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
        "helper": "Rent or home loan EMI, plus electricity, water, gas, cooking fuel",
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
        "helper": "Monthly average across the year (furniture is lumpy, average it out)",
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
        "helper": "Doctor visits, medicines, diagnostic tests, health insurance premiums",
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
        "helper": "Fuel, cabs, autos, metro, bus, vehicle maintenance",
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
        "helper": "Mobile data, broadband, Netflix, Spotify, YouTube Premium, etc.",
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
        "helper": "Movies, concerts, games, gym, hobbies, sports",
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
        "helper": "Tuition fees, courses, books, learning subscriptions (school fees for kids if applicable)",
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
        "helper": "Salon, cosmetics, jewelry, personal grooming products. Average jewelry across the year.",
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
