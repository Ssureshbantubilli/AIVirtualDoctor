"""
Diabetes Care Module
Provides diabetes-specific assessment, monitoring, and management guidance
tailored for Indian patients.
"""
from dataclasses import dataclass, field
from typing import Optional
from enum import Enum


class DiabetesType(Enum):
    TYPE_1 = "Type 1 Diabetes"
    TYPE_2 = "Type 2 Diabetes"
    GESTATIONAL = "Gestational Diabetes"
    PRE_DIABETES = "Pre-Diabetes"
    UNKNOWN = "Unknown"


class GlucoseControlLevel(Enum):
    EXCELLENT = "Excellent"
    GOOD = "Good"
    FAIR = "Fair"
    POOR = "Poor"
    CRITICAL = "Critical"


@dataclass
class DiabetesProfile:
    """Patient's diabetes profile."""
    diabetes_type: DiabetesType = DiabetesType.UNKNOWN
    hba1c: Optional[float] = None
    fasting_glucose: Optional[float] = None
    pp_glucose: Optional[float] = None
    random_glucose: Optional[float] = None
    duration_years: Optional[int] = None
    current_medications: list = field(default_factory=list)
    complications: list = field(default_factory=list)
    family_history: str = ""
    insulin_dependent: bool = False


# Common Indian diabetes medications database
INDIAN_DIABETES_MEDICATIONS = {
    "metformin": {
        "generic": "Metformin",
        "brands": ["Glycomet", "Glucophage", "Obimet", "Cetapin"],
        "class": "Biguanide",
        "typical_dose": "500mg-2000mg/day",
        "price_range": "₹30-₹150/strip",
        "notes": "First-line therapy for Type 2 DM. Take with meals to reduce GI side effects.",
    },
    "glimepiride": {
        "generic": "Glimepiride",
        "brands": ["Amaryl", "Glimisave", "Glimy"],
        "class": "Sulfonylurea",
        "typical_dose": "1mg-4mg/day",
        "price_range": "₹40-₹180/strip",
        "notes": "Take before breakfast. Risk of hypoglycemia. Monitor blood sugar regularly.",
    },
    "voglibose": {
        "generic": "Voglibose",
        "brands": ["Volix", "Vobose", "Vocarb"],
        "class": "Alpha-glucosidase inhibitor",
        "typical_dose": "0.2mg-0.3mg TID",
        "price_range": "₹80-₹200/strip",
        "notes": "Take with first bite of each meal. Helps control post-meal sugar spikes.",
    },
    "teneligliptin": {
        "generic": "Teneligliptin",
        "brands": ["Tenepure", "Tenliday", "Ziten"],
        "class": "DPP-4 Inhibitor",
        "typical_dose": "20mg once daily",
        "price_range": "₹100-₹250/strip",
        "notes": "Popular in India. Once daily dosing. Well tolerated.",
    },
    "sitagliptin": {
        "generic": "Sitagliptin",
        "brands": ["Januvia", "Istavel", "Zita"],
        "class": "DPP-4 Inhibitor",
        "typical_dose": "50mg-100mg once daily",
        "price_range": "₹200-₹600/strip",
        "notes": "Well tolerated. Can be combined with metformin.",
    },
    "empagliflozin": {
        "generic": "Empagliflozin",
        "brands": ["Jardiance", "Gibtulio"],
        "class": "SGLT2 Inhibitor",
        "typical_dose": "10mg-25mg once daily",
        "price_range": "₹300-₹700/strip",
        "notes": "Cardio-protective benefits. Causes urinary glucose excretion. Stay hydrated.",
    },
    "dapagliflozin": {
        "generic": "Dapagliflozin",
        "brands": ["Forxiga", "Oxra"],
        "class": "SGLT2 Inhibitor",
        "typical_dose": "5mg-10mg once daily",
        "price_range": "₹250-₹600/strip",
        "notes": "Renal protective benefits. Monitor for UTIs.",
    },
    "pioglitazone": {
        "generic": "Pioglitazone",
        "brands": ["Pioz", "Piozone", "Pepar"],
        "class": "Thiazolidinedione",
        "typical_dose": "15mg-30mg once daily",
        "price_range": "₹50-₹150/strip",
        "notes": "Improves insulin sensitivity. May cause weight gain and edema.",
    },
    "insulin_glargine": {
        "generic": "Insulin Glargine",
        "brands": ["Lantus", "Basalog", "Glaritus"],
        "class": "Long-acting Insulin",
        "typical_dose": "Individualized (10-80 units/day)",
        "price_range": "₹800-₹2500/pen",
        "notes": "Once daily basal insulin. Store in refrigerator.",
    },
    "insulin_aspart": {
        "generic": "Insulin Aspart",
        "brands": ["NovoRapid", "Aspart"],
        "class": "Rapid-acting Insulin",
        "typical_dose": "Individualized before meals",
        "price_range": "₹900-₹2000/pen",
        "notes": "Inject 5-10 minutes before meals. Rapid onset of action.",
    },
    "gliclazide": {
        "generic": "Gliclazide",
        "brands": ["Diamicron", "Glizid", "Glycinorm"],
        "class": "Sulfonylurea",
        "typical_dose": "40mg-120mg/day",
        "price_range": "₹40-₹120/strip",
        "notes": "Lower hypoglycemia risk than glimepiride. Take before meals.",
    },
}

# Common combination medications in India
COMBINATION_MEDICATIONS = {
    "metformin_glimepiride": {
        "generic": "Metformin + Glimepiride",
        "brands": ["Glycomet GP", "Amaryl M", "Glimy M"],
        "typical_dose": "500/1mg to 1000/2mg",
        "price_range": "₹60-₹200/strip",
    },
    "metformin_teneligliptin": {
        "generic": "Metformin + Teneligliptin",
        "brands": ["Tenepure M", "Ziten M"],
        "typical_dose": "500/20mg to 1000/20mg",
        "price_range": "₹150-₹350/strip",
    },
    "metformin_voglibose": {
        "generic": "Metformin + Voglibose",
        "brands": ["Volix M", "PPG M"],
        "typical_dose": "500/0.2mg to 500/0.3mg",
        "price_range": "₹100-₹250/strip",
    },
    "metformin_sitagliptin": {
        "generic": "Metformin + Sitagliptin",
        "brands": ["Janumet", "Istamet"],
        "typical_dose": "500/50mg to 1000/50mg",
        "price_range": "₹250-₹650/strip",
    },
    "metformin_empagliflozin": {
        "generic": "Metformin + Empagliflozin",
        "brands": ["Jardiance Met", "Gibtulio M"],
        "typical_dose": "500/10mg to 1000/25mg",
        "price_range": "₹350-₹750/strip",
    },
}


class DiabetesCareModule:
    """Handles diabetes-specific assessments and recommendations."""

    def __init__(self):
        self.medications_db = INDIAN_DIABETES_MEDICATIONS
        self.combinations_db = COMBINATION_MEDICATIONS

    def assess_glucose_control(self, profile: DiabetesProfile) -> dict:
        """Assess the patient's glucose control level."""
        assessment = {
            "level": None,
            "hba1c_status": "",
            "fasting_status": "",
            "pp_status": "",
            "alerts": [],
            "recommendations": [],
        }

        # HbA1c Assessment (RSSDI Guidelines)
        if profile.hba1c is not None:
            if profile.hba1c < 5.7:
                assessment["hba1c_status"] = "Normal (Non-diabetic range)"
                assessment["level"] = GlucoseControlLevel.EXCELLENT
            elif profile.hba1c < 6.5:
                assessment["hba1c_status"] = "Pre-diabetes range"
                assessment["level"] = GlucoseControlLevel.FAIR
                assessment["alerts"].append(
                    "HbA1c indicates pre-diabetes. Lifestyle modification strongly recommended."
                )
            elif profile.hba1c < 7.0:
                assessment["hba1c_status"] = "At target for most diabetics"
                assessment["level"] = GlucoseControlLevel.GOOD
            elif profile.hba1c < 8.0:
                assessment["hba1c_status"] = "Above target — medication review needed"
                assessment["level"] = GlucoseControlLevel.FAIR
                assessment["alerts"].append(
                    "HbA1c above target. Consider medication adjustment."
                )
            elif profile.hba1c < 10.0:
                assessment["hba1c_status"] = "Poorly controlled"
                assessment["level"] = GlucoseControlLevel.POOR
                assessment["alerts"].append(
                    "ALERT: HbA1c significantly elevated. Urgent medication review required."
                )
            else:
                assessment["hba1c_status"] = "CRITICALLY HIGH"
                assessment["level"] = GlucoseControlLevel.CRITICAL
                assessment["alerts"].append(
                    "CRITICAL: HbA1c > 10%. Immediate specialist consultation required. "
                    "Consider insulin initiation."
                )

        # Fasting Glucose Assessment
        if profile.fasting_glucose is not None:
            if profile.fasting_glucose < 70:
                assessment["fasting_status"] = "LOW — Hypoglycemia risk"
                assessment["alerts"].append(
                    "WARNING: Fasting glucose below 70 mg/dL. Check for hypoglycemia symptoms."
                )
            elif profile.fasting_glucose < 100:
                assessment["fasting_status"] = "Normal"
            elif profile.fasting_glucose < 126:
                assessment["fasting_status"] = "Impaired fasting glucose (Pre-diabetes)"
            elif profile.fasting_glucose < 200:
                assessment["fasting_status"] = "Diabetic range — above target"
            else:
                assessment["fasting_status"] = "CRITICALLY HIGH"
                assessment["alerts"].append(
                    "CRITICAL: Fasting glucose > 200 mg/dL. Seek immediate medical attention."
                )

        # Post-Prandial Glucose Assessment
        if profile.pp_glucose is not None:
            if profile.pp_glucose < 70:
                assessment["pp_status"] = "LOW — Hypoglycemia"
                assessment["alerts"].append(
                    "WARNING: Post-meal glucose below 70 mg/dL."
                )
            elif profile.pp_glucose < 140:
                assessment["pp_status"] = "Normal"
            elif profile.pp_glucose < 200:
                assessment["pp_status"] = "Elevated (Pre-diabetes / Above target)"
            elif profile.pp_glucose < 300:
                assessment["pp_status"] = "High — Poor control"
            else:
                assessment["pp_status"] = "CRITICALLY HIGH"
                assessment["alerts"].append(
                    "CRITICAL: Post-meal glucose > 300 mg/dL. Immediate attention needed."
                )

        return assessment

    def get_medication_info(self, medication_name: str) -> dict:
        """Look up medication information from the database."""
        key = medication_name.lower().replace(" ", "_").replace("-", "_")
        # Search in single medications
        if key in self.medications_db:
            return self.medications_db[key]
        # Search in combinations
        if key in self.combinations_db:
            return self.combinations_db[key]
        # Fuzzy search by brand name
        for med_key, med_info in {**self.medications_db, **self.combinations_db}.items():
            for brand in med_info.get("brands", []):
                if medication_name.lower() in brand.lower():
                    return med_info
        return None

    def get_monitoring_schedule(self, profile: DiabetesProfile) -> dict:
        """Generate a monitoring schedule based on patient profile."""
        schedule = {
            "daily": [],
            "weekly": [],
            "monthly": [],
            "quarterly": [],
            "annually": [],
        }

        if profile.insulin_dependent:
            schedule["daily"].extend([
                "Fasting blood glucose (before breakfast)",
                "Pre-meal blood glucose (before lunch and dinner)",
                "Post-meal blood glucose (2 hours after meals)",
                "Bedtime blood glucose",
            ])
        else:
            schedule["daily"].extend([
                "Fasting blood glucose (at least 3 times/week)",
            ])
            schedule["weekly"].extend([
                "Post-meal blood glucose check (alternate meals)",
            ])

        schedule["monthly"].extend([
            "Blood pressure measurement",
            "Weight and BMI tracking",
            "Foot examination (self-check)",
        ])

        schedule["quarterly"].extend([
            "HbA1c test",
            "Doctor consultation",
            "Kidney function test (if complications present)",
        ])

        schedule["annually"].extend([
            "Complete lipid profile",
            "Kidney function test (Creatinine, eGFR, Urine albumin)",
            "Liver function test",
            "Eye examination (Fundoscopy for retinopathy)",
            "ECG / Cardiac evaluation",
            "Complete blood count",
            "Thyroid function test",
            "Foot examination by specialist",
            "Dental check-up",
        ])

        return schedule

    def check_emergency_signs(self, symptoms: list) -> dict:
        """Check for diabetes emergency warning signs."""
        emergency_symptoms = {
            "very high blood sugar": {
                "condition": "Diabetic Ketoacidosis (DKA) / Hyperglycemic Emergency",
                "action": "Call 108 or go to the nearest emergency room IMMEDIATELY",
                "severity": "CRITICAL",
            },
            "fruity breath": {
                "condition": "Possible Diabetic Ketoacidosis (DKA)",
                "action": "Seek emergency care immediately. Do not delay.",
                "severity": "CRITICAL",
            },
            "excessive thirst with vomiting": {
                "condition": "Possible DKA or Hyperglycemic Hyperosmolar State",
                "action": "Emergency room visit needed urgently",
                "severity": "CRITICAL",
            },
            "confusion": {
                "condition": "Possible severe hypo/hyperglycemia",
                "action": "Check blood sugar immediately. If low, give glucose. Call 108.",
                "severity": "CRITICAL",
            },
            "unconscious": {
                "condition": "Diabetic emergency",
                "action": "Call 108 IMMEDIATELY. Do not give anything by mouth.",
                "severity": "CRITICAL",
            },
            "chest pain": {
                "condition": "Possible cardiac event (higher risk in diabetics)",
                "action": "Call 108 immediately. Chew an aspirin if available.",
                "severity": "CRITICAL",
            },
            "blurred vision sudden": {
                "condition": "Possible retinal emergency or stroke",
                "action": "Seek immediate ophthalmology/emergency consultation",
                "severity": "HIGH",
            },
            "foot ulcer": {
                "condition": "Diabetic foot complication",
                "action": "See a doctor within 24 hours. Keep wound clean and dry.",
                "severity": "HIGH",
            },
            "numbness tingling": {
                "condition": "Possible diabetic neuropathy",
                "action": "Schedule doctor visit within the week",
                "severity": "MODERATE",
            },
        }

        alerts = []
        for symptom in symptoms:
            symptom_lower = symptom.lower()
            for key, info in emergency_symptoms.items():
                if any(word in symptom_lower for word in key.split()):
                    alerts.append({
                        "symptom": symptom,
                        "condition": info["condition"],
                        "action": info["action"],
                        "severity": info["severity"],
                    })
                    break

        return {
            "has_emergency": any(a["severity"] == "CRITICAL" for a in alerts),
            "alerts": alerts,
        }

    def list_medications_by_class(self, med_class: str = None) -> list:
        """List all medications, optionally filtered by class."""
        results = []
        for key, med in self.medications_db.items():
            if med_class is None or med_class.lower() in med.get("class", "").lower():
                results.append(med)
        return results

    def format_assessment_report(self, profile: DiabetesProfile) -> str:
        """Generate a formatted assessment report."""
        assessment = self.assess_glucose_control(profile)
        schedule = self.get_monitoring_schedule(profile)

        report = []
        report.append("=" * 60)
        report.append("       DIABETES ASSESSMENT REPORT")
        report.append("=" * 60)
        report.append("")

        report.append(f"Diabetes Type: {profile.diabetes_type.value}")
        if profile.duration_years:
            report.append(f"Duration: {profile.duration_years} years")
        report.append("")

        report.append("--- Glucose Control Assessment ---")
        if assessment["hba1c_status"]:
            report.append(f"  HbA1c: {profile.hba1c}% — {assessment['hba1c_status']}")
        if assessment["fasting_status"]:
            report.append(
                f"  Fasting Glucose: {profile.fasting_glucose} mg/dL — {assessment['fasting_status']}"
            )
        if assessment["pp_status"]:
            report.append(
                f"  PP Glucose: {profile.pp_glucose} mg/dL — {assessment['pp_status']}"
            )
        report.append("")

        if assessment["alerts"]:
            report.append("--- ALERTS ---")
            for alert in assessment["alerts"]:
                report.append(f"  ⚠ {alert}")
            report.append("")

        if profile.current_medications:
            report.append("--- Current Medications ---")
            for med in profile.current_medications:
                report.append(f"  • {med}")
            report.append("")

        report.append("--- Recommended Monitoring Schedule ---")
        for freq, tasks in schedule.items():
            if tasks:
                report.append(f"  {freq.capitalize()}:")
                for task in tasks:
                    report.append(f"    • {task}")
        report.append("")
        report.append("=" * 60)

        return "\n".join(report)
