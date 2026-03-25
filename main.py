#!/usr/bin/env python3
"""
GenAI Virtual Doctor — AI Health Assistant for Indian Patients
Main CLI Application

Features:
  1. Interactive AI Consultation (OpenAI GPT)
  2. Diabetes Care & Assessment
  3. Nutrition Advisory (Indian Diet)
  4. Prescription Analysis
  5. Doctor Recommendations (Practo)
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import APP_NAME, APP_VERSION, DISCLAIMER, OPENAI_API_KEY, INDIAN_CITIES
from utils.helpers import (
    Colors, colorize, print_header, print_subheader, print_success,
    print_warning, print_error, print_info, print_doctor_response,
    print_menu, get_input, get_choice, get_yes_no, clear_screen, print_loading,
)
from modules.diabetes_care import (
    DiabetesCareModule, DiabetesProfile, DiabetesType, GlucoseControlLevel,
)
from modules.nutrition_advisor import NutritionAdvisor, NutritionProfile
from modules.prescription_analyzer import PrescriptionAnalyzer


def check_api_key():
    """Check if OpenAI API key is configured."""
    if not OPENAI_API_KEY:
        print_error("OpenAI API key not found!")
        print_info("Please set your API key in one of these ways:")
        print("    1. Create a .env file with: OPENAI_API_KEY=your_key_here")
        print("    2. Set environment variable: export OPENAI_API_KEY=your_key_here")
        print()
        return False
    return True


# ─────────────────────────────────────────────
# 1. Interactive AI Consultation
# ─────────────────────────────────────────────
def run_consultation():
    """Run interactive AI doctor consultation."""
    if not check_api_key():
        return

    from modules.conversation_engine import ConversationEngine

    print_header("AI Doctor Consultation")
    print_info("You are now in a consultation with Dr. VirtualDoc.")
    print_info("Type 'quit' to end | 'summary' for consultation summary | 'clear' to restart")
    print()

    # Optionally collect patient info
    patient_info = {}
    if get_yes_no("Would you like to provide basic information for a personalized consultation?"):
        patient_info["name"] = get_input("Your name")
        patient_info["age"] = get_input("Age")
        patient_info["gender"] = get_input("Gender (Male/Female)")
        patient_info["city"] = get_input("City")

        if get_yes_no("Do you have diabetes or suspect you might?"):
            patient_info["diabetes_type"] = get_input(
                "Diabetes type (Type 1/Type 2/Pre-diabetes/Gestational/Unknown)", "Unknown"
            )
            patient_info["hba1c"] = get_input("Latest HbA1c (%) [leave blank if unknown]")
            patient_info["fasting_glucose"] = get_input("Fasting glucose (mg/dL) [leave blank if unknown]")
            patient_info["medications"] = get_input("Current medications (comma-separated)")

    engine = ConversationEngine()
    print_loading("Connecting to Dr. VirtualDoc")

    greeting = engine.start_consultation(patient_info if patient_info else None)
    print_doctor_response(greeting)

    while True:
        try:
            user_input = input(colorize("  You: ", Colors.BOLD + Colors.BLUE)).strip()
        except (KeyboardInterrupt, EOFError):
            print("\n")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            if get_yes_no("Would you like a consultation summary before leaving?"):
                print_loading("Generating summary")
                summary = engine.get_summary()
                print_doctor_response(summary)
            print_success("Consultation ended. Stay healthy!")
            break
        elif user_input.lower() == "summary":
            print_loading("Generating summary")
            summary = engine.get_summary()
            print_doctor_response(summary)
        elif user_input.lower() == "clear":
            engine.reset()
            greeting = engine.start_consultation(patient_info if patient_info else None)
            print_doctor_response(greeting)
        else:
            print_loading("Dr. VirtualDoc is thinking")
            response = engine.chat(user_input)
            print_doctor_response(response)


# ─────────────────────────────────────────────
# 2. Diabetes Assessment
# ─────────────────────────────────────────────
def run_diabetes_assessment():
    """Run diabetes care assessment."""
    print_header("Diabetes Care Assessment")

    care = DiabetesCareModule()

    # Collect diabetes data
    print_subheader("Please enter your diabetes information")

    type_options = ["Type 1 Diabetes", "Type 2 Diabetes", "Pre-Diabetes", "Gestational Diabetes", "Unknown"]
    print_menu(type_options, "Diabetes Type")
    type_choice = get_choice("Select diabetes type", 5)
    type_map = {
        1: DiabetesType.TYPE_1, 2: DiabetesType.TYPE_2,
        3: DiabetesType.PRE_DIABETES, 4: DiabetesType.GESTATIONAL,
        5: DiabetesType.UNKNOWN,
    }
    diabetes_type = type_map.get(type_choice, DiabetesType.UNKNOWN)

    hba1c_str = get_input("HbA1c (%) [e.g., 7.2]")
    fasting_str = get_input("Fasting blood glucose (mg/dL) [e.g., 126]")
    pp_str = get_input("Post-meal (PP) glucose (mg/dL) [e.g., 180]")
    duration_str = get_input("Years since diagnosis [e.g., 5]")
    medications_str = get_input("Current medications (comma-separated)")
    insulin = get_yes_no("Are you on insulin?", default=False)

    # Build profile
    profile = DiabetesProfile(
        diabetes_type=diabetes_type,
        hba1c=float(hba1c_str) if hba1c_str else None,
        fasting_glucose=float(fasting_str) if fasting_str else None,
        pp_glucose=float(pp_str) if pp_str else None,
        duration_years=int(duration_str) if duration_str else None,
        current_medications=[m.strip() for m in medications_str.split(",") if m.strip()] if medications_str else [],
        insulin_dependent=insulin,
    )

    # Generate and display report
    print_loading("Analyzing your diabetes data")
    report = care.format_assessment_report(profile)
    print()
    print(report)

    # Check for emergency symptoms
    if get_yes_no("\nAre you experiencing any concerning symptoms right now?", default=False):
        symptoms_str = get_input("Describe your symptoms (comma-separated)")
        if symptoms_str:
            symptoms = [s.strip() for s in symptoms_str.split(",")]
            emergency_check = care.check_emergency_signs(symptoms)
            if emergency_check["has_emergency"]:
                print()
                print(colorize("  *** EMERGENCY ALERT ***", Colors.BG_RED + Colors.WHITE + Colors.BOLD))
                for alert in emergency_check["alerts"]:
                    print(colorize(f"  Symptom: {alert['symptom']}", Colors.RED))
                    print(colorize(f"  Possible: {alert['condition']}", Colors.RED))
                    print(colorize(f"  Action:  {alert['action']}", Colors.BOLD + Colors.RED))
                    print()
            elif emergency_check["alerts"]:
                for alert in emergency_check["alerts"]:
                    print_warning(f"{alert['symptom']}: {alert['condition']}")
                    print_info(f"  Recommended: {alert['action']}")
            else:
                print_info("No emergency signs detected, but please consult your doctor for proper evaluation.")

    # Offer AI-powered detailed advice
    if check_api_key() and get_yes_no("\nWould you like AI-powered detailed diabetes management advice?"):
        from modules.conversation_engine import ConversationEngine
        engine = ConversationEngine()
        print_loading("Generating personalized diabetes advice")
        advice = engine.get_diabetes_advice({
            "diabetes_type": profile.diabetes_type.value,
            "hba1c": profile.hba1c,
            "fasting_glucose": profile.fasting_glucose,
            "pp_glucose": profile.pp_glucose,
            "medications": ", ".join(profile.current_medications),
            "duration": f"{profile.duration_years} years" if profile.duration_years else None,
        })
        print_doctor_response(advice)

    # Medication lookup
    if get_yes_no("\nWould you like to look up any diabetes medication?", default=False):
        while True:
            med_name = get_input("Enter medication name (or 'done' to exit)")
            if med_name.lower() == "done":
                break
            info = care.get_medication_info(med_name)
            if info:
                print_subheader(f"Medication: {info.get('generic', med_name)}")
                print(f"  Brands:     {', '.join(info.get('brands', []))}")
                print(f"  Class:      {info.get('class', 'N/A')}")
                print(f"  Dose:       {info.get('typical_dose', 'N/A')}")
                print(f"  Price:      {info.get('price_range', 'N/A')}")
                print(f"  Notes:      {info.get('notes', 'N/A')}")
            else:
                print_warning(f"'{med_name}' not found in local database.")


# ─────────────────────────────────────────────
# 3. Nutrition Advisory
# ─────────────────────────────────────────────
def run_nutrition_advisory():
    """Run nutrition advisory module."""
    print_header("Nutrition Advisory — Indian Diet")

    advisor = NutritionAdvisor()

    options = [
        "Get personalized nutrition plan",
        "Search food glycemic index (GI)",
        "View low-GI foods",
        "View regional meal plan",
        "View diabetes superfoods",
        "Back to main menu",
    ]

    while True:
        print_menu(options, "Nutrition Menu")
        choice = get_choice("Select option", len(options))

        if choice == 6 or choice == 0:
            break

        elif choice == 1:
            # Personalized plan
            print_subheader("Personal Information")
            age = get_input("Age", "40")
            gender = get_input("Gender (Male/Female)", "Male")
            weight = get_input("Weight (kg)", "75")
            height = get_input("Height (cm)", "170")
            diet_type = get_input("Diet (Vegetarian/Non-Vegetarian/Eggetarian/Vegan)", "Vegetarian")
            activity = get_input("Activity level (Sedentary/Light/Moderate/Active)", "Sedentary")
            region = get_input("Region (North India/South India/West India/East India)", "North India")
            diabetes = get_input("Diabetes type (Type 1/Type 2/Pre-diabetes/None)", "Type 2")
            allergies = get_input("Food allergies (comma-separated, or none)")

            profile = NutritionProfile(
                age=int(age) if age else 40,
                gender=gender,
                weight_kg=float(weight) if weight else 75,
                height_cm=float(height) if height else 170,
                diet_type=diet_type,
                activity_level=activity,
                region=region,
                diabetes_type=diabetes,
                allergies=[a.strip() for a in allergies.split(",") if a.strip()] if allergies and allergies.lower() != "none" else [],
            )

            print_loading("Generating your nutrition plan")
            report = advisor.get_nutrition_summary(profile)
            print()
            print(report)

            # Optional AI-enhanced plan
            if check_api_key() and get_yes_no("\nWould you like AI to create a detailed 7-day meal plan?"):
                from modules.conversation_engine import ConversationEngine
                engine = ConversationEngine()
                print_loading("Creating personalized meal plan with AI")
                plan = engine.get_nutrition_plan({
                    "age": age, "gender": gender, "weight": weight, "height": height,
                    "diet_type": diet_type, "activity_level": activity, "region": region,
                    "diabetes_type": diabetes, "allergies": allergies,
                })
                print_doctor_response(plan)

        elif choice == 2:
            query = get_input("Search for a food (e.g., rice, roti, dal)")
            results = advisor.search_food_gi(query)
            if results:
                print()
                print(advisor.format_gi_table(results))
            else:
                print_warning(f"No results for '{query}'. Try: rice, roti, dal, paneer, etc.")

        elif choice == 3:
            low_gi = advisor.get_foods_by_gi_category("Low")
            print()
            print(colorize("  LOW GLYCEMIC INDEX FOODS (GI < 55) — Diabetes Friendly", Colors.GREEN))
            print(advisor.format_gi_table(low_gi))

        elif choice == 4:
            regions = ["North India", "South India", "West India", "East India"]
            print_menu(regions, "Select Region")
            r_choice = get_choice("Select region", 4)
            if 1 <= r_choice <= 4:
                plan = advisor.get_meal_plan(regions[r_choice - 1])
                print_subheader(f"{regions[r_choice - 1]} Meal Plan")
                for meal_type, items in plan.items():
                    print(colorize(f"\n  {meal_type.upper()}:", Colors.BOLD))
                    for item in items:
                        print(f"    • {item}")

        elif choice == 5:
            print_subheader("Diabetes-Friendly Indian Superfoods")
            for name, info in advisor.superfoods.items():
                print(colorize(f"\n  {name}", Colors.BOLD + Colors.GREEN))
                print(f"    Benefit:  {info['benefit']}")
                print(f"    How to use: {info['usage']}")
                print(f"    Evidence: {info['evidence']}")


# ─────────────────────────────────────────────
# 4. Prescription Analysis
# ─────────────────────────────────────────────
def run_prescription_analysis():
    """Run prescription analyzer."""
    print_header("Prescription Analyzer")

    analyzer = PrescriptionAnalyzer()

    options = [
        "Analyze a prescription (enter medicines)",
        "Look up a specific medicine",
        "AI-powered deep prescription analysis",
        "Back to main menu",
    ]

    while True:
        print_menu(options, "Prescription Menu")
        choice = get_choice("Select option", len(options))

        if choice == 4 or choice == 0:
            break

        elif choice == 1:
            print_info("Enter your prescription (one medicine per line).")
            print_info("Include dosage and frequency if available.")
            print_info("Type 'done' on a new line when finished.")
            print()
            print(colorize("  Example:", Colors.DIM))
            print(colorize("    Glycomet GP 1 500mg/1mg - twice daily before meals", Colors.DIM))
            print(colorize("    Ecosprin 75mg - once daily after lunch", Colors.DIM))
            print(colorize("    Telma 40mg - once daily morning", Colors.DIM))
            print()

            lines = []
            while True:
                line = input(colorize("  > ", Colors.CYAN)).strip()
                if line.lower() == "done":
                    break
                if line:
                    lines.append(line)

            if lines:
                prescription_text = "\n".join(lines)
                print_loading("Analyzing prescription")
                report = analyzer.analyze_full_prescription(prescription_text)
                print()
                print(report)
            else:
                print_warning("No medicines entered.")

        elif choice == 2:
            med_name = get_input("Enter medicine name (brand or generic)")
            if med_name:
                # Try to find in brand mapping
                generic = analyzer.brand_map.get(med_name.lower(), med_name.lower())
                print_subheader(f"Medicine: {med_name}")
                print(f"  Generic name: {generic.title()}")
                if generic in analyzer.drug_classes:
                    info = analyzer.drug_classes[generic]
                    print(f"  Class:   {info['class']}")
                    print(f"  Purpose: {info['purpose']}")
                else:
                    print_info("Detailed info not in local database.")

        elif choice == 3:
            if not check_api_key():
                continue
            from modules.conversation_engine import ConversationEngine

            print_info("Enter the complete prescription text.")
            print_info("Type 'done' on a new line when finished.")
            print()
            lines = []
            while True:
                line = input(colorize("  > ", Colors.CYAN)).strip()
                if line.lower() == "done":
                    break
                if line:
                    lines.append(line)

            if lines:
                prescription_text = "\n".join(lines)
                engine = ConversationEngine()
                print_loading("Running AI-powered deep analysis")
                analysis = engine.analyze_prescription(prescription_text)
                print_doctor_response(analysis)
            else:
                print_warning("No prescription entered.")


# ─────────────────────────────────────────────
# 5. Doctor Recommendations
# ─────────────────────────────────────────────
def run_doctor_recommendations():
    """Run doctor recommendation module."""
    print_header("Find Best Doctors Near You")

    from modules.doctor_recommender import DoctorRecommender

    recommender = DoctorRecommender()

    options = [
        "Search doctors by specialization & city",
        "Get specialist suggestion for a condition",
        "Back to main menu",
    ]

    while True:
        print_menu(options, "Doctor Search Menu")
        choice = get_choice("Select option", len(options))

        if choice == 3 or choice == 0:
            break

        elif choice == 1:
            city = get_input("Enter city", "hyderabad")
            print_info("Common specializations: Diabetologist, Endocrinologist, General Physician,")
            print_info("Cardiologist, Nephrologist, Ophthalmologist, Dietitian, Neurologist")
            specialization = get_input("Enter specialization", "Diabetologist")
            max_results = get_input("Number of results", "10")

            print_loading(f"Searching for {specialization}s in {city.title()} on Practo")
            doctors = recommender.search_doctors(
                city=city,
                specialization=specialization,
                max_results=int(max_results) if max_results else 10,
            )

            if doctors:
                report = recommender.format_doctor_list(doctors)
                print()
                print(report)
            else:
                print_warning("No results found via scraping.")
                print_info(f"Visit: https://www.practo.com/{city.lower()}/doctor/{specialization.lower().replace(' ', '-')}")

        elif choice == 2:
            condition = get_input("Describe your condition (e.g., diabetes, diabetic retinopathy, high BP)")
            specialists = recommender.get_specialist_for_condition(condition)
            print_subheader(f"Recommended Specialists for '{condition}'")
            for i, spec in enumerate(specialists, 1):
                print(f"  {i}. {spec}")

            if get_yes_no(f"\nWould you like to search for {specialists[0]}s in your city?"):
                city = get_input("Enter your city", "hyderabad")
                print_loading(f"Searching for {specialists[0]}s in {city.title()}")
                doctors = recommender.search_doctors(city=city, specialization=specialists[0])
                if doctors:
                    print()
                    print(recommender.format_doctor_list(doctors))
                else:
                    print_info(f"Visit Practo directly: https://www.practo.com/{city.lower()}/doctor/{specialists[0].lower().replace(' ', '-')}")


# ─────────────────────────────────────────────
# Main Menu
# ─────────────────────────────────────────────
def main():
    """Main application entry point."""
    clear_screen()
    print(colorize(DISCLAIMER, Colors.YELLOW))
    print_header(f"{APP_NAME} v{APP_VERSION}")

    api_status = colorize("[API Ready]", Colors.GREEN) if OPENAI_API_KEY else colorize("[API Key Missing]", Colors.RED)
    print(f"  OpenAI Status: {api_status}")
    print()

    main_options = [
        "Consult with AI Doctor (Interactive Chat)",
        "Diabetes Care Assessment",
        "Nutrition Advisory (Indian Diet)",
        "Prescription Analyzer",
        "Find Best Doctors Near You (Practo)",
        "Exit",
    ]

    while True:
        print_menu(main_options, "MAIN MENU")
        choice = get_choice("Select option", len(main_options))

        if choice == 0 or choice == 6:
            print()
            print_success("Thank you for using Virtual Doctor. Stay healthy!")
            print_info("Remember: Always consult a qualified doctor for medical decisions.")
            print()
            break
        elif choice == 1:
            run_consultation()
        elif choice == 2:
            run_diabetes_assessment()
        elif choice == 3:
            run_nutrition_advisory()
        elif choice == 4:
            run_prescription_analysis()
        elif choice == 5:
            run_doctor_recommendations()


if __name__ == "__main__":
    main()
