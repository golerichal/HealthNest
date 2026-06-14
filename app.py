import streamlit as st
import random

st.title("🍽️ HEALTHNEST")
st.subheader("Smart Meal Planner for Healthy Living")

# -------- USER INPUT --------
name = st.text_input("Enter your name")

mode = st.selectbox(
    "Select your health input type",
    ["Enter Sugar Levels", "I don't have test (use general plan)"]
)

if mode == "Enter Sugar Levels":
    fasting = st.number_input("Fasting Sugar (mg/dL)")
    postmeal = st.number_input("Post Meal Sugar (mg/dL)")
else:
    fasting = 0
    postmeal = 0

diet = st.selectbox("Select Diet Type", ["veg", "non-veg", "both"])
allergy = st.selectbox("Any Allergy?", ["none", "nuts", "milk", "gluten"])
dislikes = st.text_input("Enter dislikes (comma separated)").lower().split(",")

# -------- FILTER FUNCTION --------
def filter_food(items):
    filtered = []

    for item in items:
        item_lower = item.lower()

        if dislikes != ['']:
            if any(d.strip() in item_lower for d in dislikes):
                continue

        if allergy == "nuts" and "nut" in item_lower:
            continue
        elif allergy == "milk" and ("milk" in item_lower or "paneer" in item_lower):
            continue
        elif allergy == "gluten" and ("roti" in item_lower or "bread" in item_lower):
            continue

        filtered.append(item)

    return filtered if filtered else items

# -------- SMART CHEAT DAYS --------
def get_smart_cheat_days(category):
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    weekends = ["Saturday","Sunday"]

    if category == "normal":
        first = random.choice(weekends)
        possible = [d for d in days if abs(days.index(d) - days.index(first)) > 1]
        second = random.choice(possible)
        return [first, second]

    elif category == "prediabetes":
        return [random.choice(weekends)]

    else:
        return []

# -------- BUTTON --------
if st.button("Generate Plan"):

    # -------- CLASSIFICATION --------
    if mode == "Enter Sugar Levels":
        if fasting >= 126 or postmeal >= 200:
            category = "diabetes"
            st.error("⚠️ You are in DIABETES category")

        elif (100 <= fasting <= 125) or (140 <= postmeal <= 199):
            category = "prediabetes"
            st.warning("⚠️ You are in PREDIABETES category")

        else:
            category = "normal"
            st.success("✅ You are in NORMAL category")

    else:
        category = "normal"
        st.info("Using general healthy meal plan")

    # -------- MEAL DATA --------
    meals_data = {

        "veg": {
            "breakfast": ["Oats", "Poha", "Upma", "Idli", "Daliya"],
            "lunch": ["Roti + Sabzi", "Rice + Dal", "Khichdi"],
            "dinner": ["Soup + Salad", "Veg Stir Fry", "Light Khichdi"],
            "snacks": ["Fruits", "Nuts", "Roasted Chana"]
        },

        "non-veg": {
            "breakfast": ["Boiled Eggs", "Omelette"],
            "lunch": ["Chicken + Roti", "Fish + Rice"],
            "dinner": ["Grilled Chicken", "Chicken Soup"],
            "snacks": ["Eggs", "Nuts"]
        },

        "both": {
            "breakfast": ["Oats", "Eggs", "Poha"],
            "lunch": ["Veg + Roti", "Chicken + Roti"],
            "dinner": ["Soup", "Chicken", "Veg Stir Fry"],
            "snacks": ["Fruits", "Nuts", "Eggs"]
        }
    }

    user_meals = meals_data[diet]

    # -------- APPLY FILTER --------
    b = filter_food(user_meals["breakfast"])
    l = filter_food(user_meals["lunch"])
    s = filter_food(user_meals["snacks"])
    d = filter_food(user_meals["dinner"])

    # -------- CHEAT DAYS --------
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

if category == "normal":
    cheat_days = ["Wednesday", "Sunday"]

elif category == "prediabetes":
    cheat_days = ["Sunday"]

else:
    cheat_days = []

for i, day in enumerate(days):
    st.markdown(f"### 📅 {day}")

    st.write(f"Breakfast: {b[i % len(b)]}")
    st.write(f"Lunch: {l[i % len(l)]}")
    st.write(f"Snacks: {s[i % len(s)]}")
    st.write(f"Dinner: {d[i % len(d)]}")

    if day in cheat_days:
        st.success("👉 Cheat Meal Allowed 🍕")

    st.markdown("---")

    if day in cheat_days:
        st.success("👉 Cheat Meal Allowed 🍕")

    st.markdown("---")

    # -------- DIABETES WARNING --------
    if category == "diabetes":
        st.warning("⚠️ Only 1 cheat meal allowed in 15 days. Avoid frequent cheat meals.")