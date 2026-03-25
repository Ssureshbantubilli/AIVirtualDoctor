"""
Nutrition Advisory Module
Provides Indian diet-specific nutrition guidance for diabetic patients.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class NutritionProfile:
    """Patient's nutrition-related profile."""
    age: int = 0
    gender: str = ""
    weight_kg: float = 0
    height_cm: float = 0
    diet_type: str = "Vegetarian"  # Vegetarian, Non-Vegetarian, Eggetarian, Vegan
    activity_level: str = "Sedentary"  # Sedentary, Light, Moderate, Active, Very Active
    region: str = "North India"
    diabetes_type: str = "Type 2"
    allergies: list = None
    likes: list = None
    dislikes: list = None

    def __post_init__(self):
        if self.allergies is None:
            self.allergies = []
        if self.likes is None:
            self.likes = []
        if self.dislikes is None:
            self.dislikes = []

    @property
    def bmi(self) -> float:
        if self.height_cm > 0 and self.weight_kg > 0:
            return round(self.weight_kg / ((self.height_cm / 100) ** 2), 1)
        return 0

    @property
    def bmi_category(self) -> str:
        """BMI categories adjusted for Asian/Indian population."""
        bmi = self.bmi
        if bmi == 0:
            return "Unknown"
        elif bmi < 18.5:
            return "Underweight"
        elif bmi < 23.0:  # Asian cutoff (lower than Western 25)
            return "Normal"
        elif bmi < 25.0:
            return "Overweight (Asian criteria)"
        elif bmi < 30.0:
            return "Obese Class I"
        else:
            return "Obese Class II+"

    @property
    def daily_calorie_needs(self) -> int:
        """Estimate daily calorie needs using Mifflin-St Jeor equation."""
        if self.weight_kg <= 0 or self.height_cm <= 0 or self.age <= 0:
            return 0
        if self.gender.lower() in ["male", "m"]:
            bmr = 10 * self.weight_kg + 6.25 * self.height_cm - 5 * self.age + 5
        else:
            bmr = 10 * self.weight_kg + 6.25 * self.height_cm - 5 * self.age - 161

        activity_multipliers = {
            "sedentary": 1.2,
            "light": 1.375,
            "moderate": 1.55,
            "active": 1.725,
            "very active": 1.9,
        }
        multiplier = activity_multipliers.get(self.activity_level.lower(), 1.2)
        return int(bmr * multiplier)


# Glycemic Index Database for Common Indian Foods
INDIAN_FOODS_GI = {
    # Grains & Cereals
    "White Rice (polished)": {"gi": 73, "category": "High", "serving": "1 katori (150g cooked)", "calories": 180, "carbs": 40},
    "Brown Rice": {"gi": 50, "category": "Low", "serving": "1 katori (150g cooked)", "calories": 165, "carbs": 35},
    "Whole Wheat Roti": {"gi": 62, "category": "Medium", "serving": "1 medium (30g flour)", "calories": 100, "carbs": 20},
    "Multigrain Roti": {"gi": 52, "category": "Low", "serving": "1 medium", "calories": 95, "carbs": 18},
    "Bajra Roti": {"gi": 55, "category": "Medium", "serving": "1 medium", "calories": 110, "carbs": 22},
    "Jowar Roti": {"gi": 62, "category": "Medium", "serving": "1 medium", "calories": 105, "carbs": 21},
    "Ragi Roti": {"gi": 57, "category": "Medium", "serving": "1 medium", "calories": 100, "carbs": 20},
    "Oats (plain)": {"gi": 55, "category": "Medium", "serving": "1 katori cooked", "calories": 150, "carbs": 27},
    "Poha (flattened rice)": {"gi": 64, "category": "Medium", "serving": "1 plate", "calories": 180, "carbs": 32},
    "Upma (semolina)": {"gi": 66, "category": "Medium", "serving": "1 katori", "calories": 200, "carbs": 30},
    "Idli": {"gi": 60, "category": "Medium", "serving": "2 pieces", "calories": 130, "carbs": 26},
    "Dosa (plain)": {"gi": 66, "category": "Medium", "serving": "1 medium", "calories": 120, "carbs": 22},

    # Pulses & Legumes
    "Moong Dal": {"gi": 38, "category": "Low", "serving": "1 katori cooked", "calories": 105, "carbs": 18},
    "Chana Dal": {"gi": 28, "category": "Low", "serving": "1 katori cooked", "calories": 120, "carbs": 20},
    "Toor Dal": {"gi": 42, "category": "Low", "serving": "1 katori cooked", "calories": 115, "carbs": 19},
    "Rajma (Kidney Beans)": {"gi": 29, "category": "Low", "serving": "1 katori cooked", "calories": 130, "carbs": 22},
    "Chole (Chickpeas)": {"gi": 33, "category": "Low", "serving": "1 katori cooked", "calories": 140, "carbs": 24},
    "Masoor Dal": {"gi": 30, "category": "Low", "serving": "1 katori cooked", "calories": 110, "carbs": 19},
    "Sprouts (mixed)": {"gi": 25, "category": "Low", "serving": "1 katori", "calories": 80, "carbs": 12},

    # Vegetables
    "Bitter Gourd (Karela)": {"gi": 15, "category": "Low", "serving": "1 katori", "calories": 20, "carbs": 4},
    "Bottle Gourd (Lauki)": {"gi": 15, "category": "Low", "serving": "1 katori", "calories": 15, "carbs": 3},
    "Spinach (Palak)": {"gi": 15, "category": "Low", "serving": "1 katori", "calories": 25, "carbs": 3},
    "Methi (Fenugreek leaves)": {"gi": 15, "category": "Low", "serving": "1 katori", "calories": 30, "carbs": 5},
    "Potato": {"gi": 78, "category": "High", "serving": "1 medium", "calories": 100, "carbs": 22},
    "Sweet Potato (Shakarkandi)": {"gi": 54, "category": "Low", "serving": "1 medium", "calories": 90, "carbs": 20},
    "Lady Finger (Bhindi)": {"gi": 20, "category": "Low", "serving": "1 katori", "calories": 30, "carbs": 6},
    "Cabbage": {"gi": 10, "category": "Low", "serving": "1 katori", "calories": 20, "carbs": 4},
    "Cauliflower (Gobi)": {"gi": 15, "category": "Low", "serving": "1 katori", "calories": 25, "carbs": 5},

    # Fruits
    "Apple": {"gi": 36, "category": "Low", "serving": "1 medium", "calories": 72, "carbs": 19},
    "Guava (Amrood)": {"gi": 12, "category": "Low", "serving": "1 medium", "calories": 68, "carbs": 14},
    "Papaya": {"gi": 60, "category": "Medium", "serving": "1 cup diced", "calories": 55, "carbs": 14},
    "Banana": {"gi": 51, "category": "Medium", "serving": "1 medium", "calories": 105, "carbs": 27},
    "Mango": {"gi": 56, "category": "Medium", "serving": "1 cup sliced", "calories": 100, "carbs": 25},
    "Watermelon": {"gi": 72, "category": "High", "serving": "1 cup", "calories": 46, "carbs": 12},
    "Jamun (Indian Blackberry)": {"gi": 25, "category": "Low", "serving": "1 cup", "calories": 60, "carbs": 14},
    "Orange": {"gi": 43, "category": "Low", "serving": "1 medium", "calories": 62, "carbs": 15},
    "Pomegranate": {"gi": 35, "category": "Low", "serving": "1/2 cup seeds", "calories": 72, "carbs": 16},

    # Dairy
    "Curd/Dahi (plain)": {"gi": 28, "category": "Low", "serving": "1 katori", "calories": 60, "carbs": 5},
    "Buttermilk (Chaas)": {"gi": 20, "category": "Low", "serving": "1 glass", "calories": 40, "carbs": 4},
    "Paneer": {"gi": 0, "category": "Low", "serving": "50g", "calories": 130, "carbs": 1},
    "Milk (full fat)": {"gi": 31, "category": "Low", "serving": "1 glass", "calories": 150, "carbs": 12},

    # Snacks & Others
    "Samosa": {"gi": 70, "category": "High", "serving": "1 piece", "calories": 250, "carbs": 28},
    "Jalebi": {"gi": 90, "category": "High", "serving": "2 pieces", "calories": 300, "carbs": 50},
    "Roasted Chana": {"gi": 28, "category": "Low", "serving": "1 katori", "calories": 120, "carbs": 20},
    "Peanuts": {"gi": 14, "category": "Low", "serving": "1 handful (30g)", "calories": 170, "carbs": 5},
    "Almonds (Badam)": {"gi": 0, "category": "Low", "serving": "10 pieces", "calories": 70, "carbs": 2},
    "Walnuts (Akhrot)": {"gi": 0, "category": "Low", "serving": "5 halves", "calories": 90, "carbs": 2},
}

# Regional Indian Meal Suggestions
REGIONAL_MEAL_PLANS = {
    "North India": {
        "breakfast": [
            "Multigrain roti + paneer bhurji + mint chutney",
            "Moong dal chilla + curd + cucumber",
            "Besan chilla + green chutney + buttermilk",
            "Oats upma with vegetables + green tea",
            "Stuffed paratha (methi/palak) with curd (limit to 1)",
        ],
        "lunch": [
            "2 multigrain roti + dal + sabzi (karela/bhindi/gobi) + salad + curd",
            "1 katori brown rice + rajma + cucumber raita + salad",
            "2 bajra roti + palak paneer (low oil) + salad + buttermilk",
            "Chole (with less oil) + 1 roti + salad + curd",
        ],
        "dinner": [
            "1 roti + dal + light sabzi + salad",
            "Khichdi (moong dal + brown rice) + kadhi + salad",
            "Vegetable soup + 1 multigrain roti + paneer tikka (grilled)",
            "Moong dal + 1 roti + sauteed vegetables",
        ],
        "snacks": [
            "Roasted chana / makhana",
            "Handful of almonds and walnuts",
            "Cucumber & carrot sticks with hummus",
            "Curd with flax seeds",
            "Green tea / kahwa",
        ],
    },
    "South India": {
        "breakfast": [
            "2 idli + sambar + coconut chutney (small portion)",
            "Ragi dosa + chutney",
            "Pesarattu (moong dal dosa) + ginger chutney",
            "Oats pongal with vegetables",
            "Ragi porridge with milk (no sugar)",
        ],
        "lunch": [
            "1 small katori brown rice + sambar + rasam + poriyal + curd",
            "Millet rice + dal + kootu + thoran",
            "Ragi mudde + saaru + palya",
            "Brown rice + fish curry (for non-veg) + vegetable thoran + buttermilk",
        ],
        "dinner": [
            "2 ragi roti + dal + vegetable curry",
            "Vegetable stew + 1 appam (or 2 idli)",
            "Drumstick sambar + small portion rice + poriyal",
            "Pesarattu + chutney + vegetable curry",
        ],
        "snacks": [
            "Sundal (boiled chickpeas/peanuts)",
            "Coconut water",
            "Steamed corn",
            "Roasted peanuts",
            "Fruit (guava, jamun, orange)",
        ],
    },
    "West India": {
        "breakfast": [
            "Thepla + curd + pickle",
            "Poha (minimal potato) + peanuts + lemon",
            "Dhokla + green chutney",
            "Bajra roti + garlic chutney + curd",
            "Sprouts bhel + lemon + onion",
        ],
        "lunch": [
            "2 bajra/jowar roti + dal + sabzi + salad + buttermilk",
            "Undhiyu (mixed vegetable) + 1 roti + curd",
            "Brown rice + fish curry (Goan) + salad",
            "Dal dhokli (whole wheat) + salad",
        ],
        "dinner": [
            "Handvo + chutney + vegetable soup",
            "1 roti + dal + grilled vegetables",
            "Khichdi + kadhi + salad",
            "Vegetable daliya (broken wheat) + curd",
        ],
        "snacks": [
            "Khakhra + green chutney",
            "Muthiya (steamed)",
            "Dry fruit chikki (sugar-free)",
            "Roasted makhana with turmeric",
        ],
    },
    "East India": {
        "breakfast": [
            "Chuda (flattened rice) with curd + fruits",
            "Sattu paratha + pickle",
            "Litti (baked) + chokha",
            "Moong dal dosa + chutney",
        ],
        "lunch": [
            "Small portion rice + dal + fish curry + vegetable + salad",
            "Brown rice + shukto + dal + sabzi",
            "Rice + machher jhol (light fish curry) + salad",
            "Dalma (dal with vegetables) + brown rice",
        ],
        "dinner": [
            "1 roti + dal + vegetable curry",
            "Khichdi + fish fry (grilled) + salad",
            "Vegetable stew + 1 roti + curd",
        ],
        "snacks": [
            "Muri (puffed rice) with peanuts + onion",
            "Sattu drink (no sugar)",
            "Roasted chana jor garam",
            "Mixed fruit bowl",
        ],
    },
}

# Diabetes-friendly Indian superfoods
DIABETES_SUPERFOODS = {
    "Methi (Fenugreek) Seeds": {
        "benefit": "Helps lower blood sugar and improves insulin sensitivity",
        "usage": "Soak 1 tsp overnight, drink water in morning. Add to roti dough.",
        "evidence": "Strong clinical evidence for glucose-lowering effect",
    },
    "Karela (Bitter Gourd)": {
        "benefit": "Contains compounds that mimic insulin action",
        "usage": "Juice (30ml morning), sabzi, or stuffed karela",
        "evidence": "Traditional use supported by some clinical studies",
    },
    "Jamun (Indian Blackberry)": {
        "benefit": "Seeds contain jamboline which helps regulate blood sugar",
        "usage": "Eat fresh fruit in season. Dried seed powder (1 tsp/day)",
        "evidence": "Traditional Ayurvedic remedy with some modern evidence",
    },
    "Dalchini (Cinnamon)": {
        "benefit": "May improve insulin sensitivity and lower fasting glucose",
        "usage": "1/2 tsp powder in warm water or add to food",
        "evidence": "Mixed but promising clinical evidence",
    },
    "Haldi (Turmeric)": {
        "benefit": "Anti-inflammatory, may help with insulin resistance",
        "usage": "Golden milk (haldi doodh), add to curries",
        "evidence": "Strong anti-inflammatory evidence; glucose benefits emerging",
    },
    "Amla (Indian Gooseberry)": {
        "benefit": "Rich in Vitamin C, may help lower blood sugar",
        "usage": "Raw, juice, murabba (sugar-free), or dried powder",
        "evidence": "Traditional use with supportive preliminary studies",
    },
    "Flax Seeds (Alsi)": {
        "benefit": "High in omega-3 and fiber, helps glucose control",
        "usage": "1 tbsp roasted/ground seeds on curd or in roti dough",
        "evidence": "Good evidence for glycemic and lipid benefits",
    },
    "Chia Seeds": {
        "benefit": "High fiber helps slow glucose absorption",
        "usage": "Soak in water/curd, add to smoothies or raita",
        "evidence": "Good evidence for satiety and mild glucose benefits",
    },
}


class NutritionAdvisor:
    """Provides personalized nutrition advice for Indian diabetic patients."""

    def __init__(self):
        self.gi_database = INDIAN_FOODS_GI
        self.meal_plans = REGIONAL_MEAL_PLANS
        self.superfoods = DIABETES_SUPERFOODS

    def get_nutrition_summary(self, profile: NutritionProfile) -> str:
        """Generate a comprehensive nutrition summary."""
        lines = []
        lines.append("=" * 60)
        lines.append("       PERSONALIZED NUTRITION REPORT")
        lines.append("=" * 60)
        lines.append("")

        # BMI Assessment
        lines.append(f"BMI: {profile.bmi} — {profile.bmi_category}")
        lines.append(f"Estimated Daily Calorie Needs: {profile.daily_calorie_needs} kcal")
        lines.append(f"Diet Type: {profile.diet_type}")
        lines.append(f"Region: {profile.region}")
        lines.append("")

        # Calorie targets for diabetes
        calorie_target = profile.daily_calorie_needs
        if profile.bmi > 25:
            calorie_target = int(calorie_target * 0.85)
            lines.append(
                f"Adjusted Target (for weight loss): {calorie_target} kcal/day"
            )
        lines.append("")

        # Macronutrient breakdown
        lines.append("--- Recommended Macronutrient Split ---")
        carbs_cal = int(calorie_target * 0.45)
        protein_cal = int(calorie_target * 0.25)
        fat_cal = int(calorie_target * 0.30)
        lines.append(f"  Carbohydrates (45%): {carbs_cal} kcal ({carbs_cal // 4}g)")
        lines.append(f"  Protein (25%):       {protein_cal} kcal ({protein_cal // 4}g)")
        lines.append(f"  Fat (30%):           {fat_cal} kcal ({fat_cal // 9}g)")
        lines.append(f"  Fiber Target:        25-30g/day")
        lines.append("")

        # Regional meal suggestions
        region_key = profile.region
        if region_key not in self.meal_plans:
            region_key = "North India"  # Default
        meals = self.meal_plans[region_key]

        lines.append(f"--- Sample Meal Ideas ({region_key}) ---")
        for meal_type, options in meals.items():
            lines.append(f"\n  {meal_type.upper()}:")
            for opt in options[:3]:
                lines.append(f"    • {opt}")
        lines.append("")

        # Superfoods
        lines.append("--- Recommended Diabetes Superfoods ---")
        for name, info in list(self.superfoods.items())[:5]:
            lines.append(f"  {name}: {info['benefit']}")
            lines.append(f"    How to use: {info['usage']}")
        lines.append("")

        lines.append("=" * 60)
        return "\n".join(lines)

    def search_food_gi(self, query: str) -> list:
        """Search for a food's glycemic index."""
        results = []
        query_lower = query.lower()
        for food, info in self.gi_database.items():
            if query_lower in food.lower():
                results.append({"food": food, **info})
        return results

    def get_foods_by_gi_category(self, category: str) -> list:
        """Get foods filtered by GI category (Low, Medium, High)."""
        results = []
        for food, info in self.gi_database.items():
            if info["category"].lower() == category.lower():
                results.append({"food": food, **info})
        return sorted(results, key=lambda x: x["gi"])

    def get_meal_plan(self, region: str) -> dict:
        """Get a meal plan for a specific region."""
        region_key = None
        for key in self.meal_plans:
            if region.lower() in key.lower():
                region_key = key
                break
        if region_key:
            return self.meal_plans[region_key]
        return self.meal_plans.get("North India", {})

    def format_gi_table(self, foods: list) -> str:
        """Format food GI data as a readable table."""
        if not foods:
            return "No matching foods found."
        lines = []
        lines.append(f"{'Food':<35} {'GI':<6} {'Category':<10} {'Calories':<10} {'Carbs(g)':<10}")
        lines.append("-" * 75)
        for food in foods:
            lines.append(
                f"{food['food']:<35} {food['gi']:<6} {food['category']:<10} "
                f"{food.get('calories', 'N/A'):<10} {food.get('carbs', 'N/A'):<10}"
            )
        return "\n".join(lines)
