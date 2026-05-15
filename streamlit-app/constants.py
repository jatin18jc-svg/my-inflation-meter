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

# User-facing form categories. Each maps 1:1 to a COICOP division above.
# The label is what the user sees in the form.
# The helper is optional sub-text explaining what to include.

USER_CATEGORIES = [
    {
        "key": "groceries",
        "label": "Groceries and home cooking",
        "helper": "Vegetables, dairy, staples, packaged food bought for home",
        "maps_to": "food_and_beverages",
    },
    {
        "key": "eating_out",
        "label": "Eating out and food delivery",
        "helper": "Restaurants, cafes, Zomato, Swiggy, hotel stays",
        "maps_to": "restaurants_accommodation",
    },
    {
        "key": "alcohol_tobacco",
        "label": "Alcohol, tobacco, paan",
        "helper": "Leave blank if not applicable",
        "maps_to": "paan_tobacco_intoxicants",
    },
    {
        "key": "clothing",
        "label": "Clothing and footwear",
        "helper": "Apparel, shoes, accessories",
        "maps_to": "clothing_footwear",
    },
    {
        "key": "housing",
        "label": "Housing (rent or EMI + utilities)",
        "helper": "Rent or home loan EMI, electricity, water, gas, cooking fuel",
        "maps_to": "housing_utilities",
    },
    {
        "key": "household_items",
        "label": "Furniture, appliances, household items",
        "helper": "Furniture, kitchen appliances, household maintenance",
        "maps_to": "furnishings_household",
    },
    {
        "key": "healthcare",
        "label": "Healthcare and medicines",
        "helper": "Doctor visits, medicines, diagnostic tests, insurance premiums",
        "maps_to": "health",
    },
    {
        "key": "transport",
        "label": "Daily commute and transport",
        "helper": "Fuel, cabs, autos, metro, bus, vehicle maintenance",
        "maps_to": "transport",
    },
    {
        "key": "internet_subscriptions",
        "label": "Internet, mobile, OTT subscriptions",
        "helper": "Mobile data, broadband, Netflix, Spotify, YouTube Premium",
        "maps_to": "information_communication",
    },
    {
        "key": "recreation",
        "label": "Entertainment and recreation",
        "helper": "Movies, games, gym, sports, hobbies",
        "maps_to": "recreation_culture",
    },
    {
        "key": "education",
        "label": "Education and books",
        "helper": "Tuition fees, courses, books, learning subscriptions",
        "maps_to": "education_services",
    },
    {
        "key": "personal_care",
        "label": "Personal care, grooming, jewelry",
        "helper": "Salon, cosmetics, jewelry, personal grooming products",
        "maps_to": "personal_care_misc",
    },
]

# Headline benchmark
HEADLINE_CPI_INFLATION = 3.48
DATA_PERIOD = "April 2026 (Provisional)"
DATA_SOURCE = "MoSPI Press Release, 12 May 2026 | CPI 2024 series (Base 2024=100)"
