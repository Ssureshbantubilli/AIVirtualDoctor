"""
Prescription Analyzer Module
Analyzes prescriptions for drug interactions, dosage verification,
and provides plain-language explanations — focused on Indian medications.
"""
import re
from typing import Optional


# Known drug interactions database (common diabetes-related)
DRUG_INTERACTIONS = {
    ("metformin", "alcohol"): {
        "severity": "HIGH",
        "description": "Risk of lactic acidosis. Avoid excessive alcohol with metformin.",
    },
    ("metformin", "contrast dye"): {
        "severity": "HIGH",
        "description": "Stop metformin 48hrs before and after contrast dye procedures.",
    },
    ("glimepiride", "fluconazole"): {
        "severity": "MODERATE",
        "description": "Fluconazole may increase glimepiride levels, risk of hypoglycemia.",
    },
    ("metformin", "glimepiride"): {
        "severity": "LOW",
        "description": "Common combination. Monitor for hypoglycemia.",
    },
    ("insulin", "glimepiride"): {
        "severity": "MODERATE",
        "description": "Increased risk of hypoglycemia. Dose adjustment may be needed.",
    },
    ("insulin", "metformin"): {
        "severity": "LOW",
        "description": "Common combination. Metformin can help reduce insulin requirement.",
    },
    ("empagliflozin", "diuretics"): {
        "severity": "MODERATE",
        "description": "Risk of dehydration and hypotension. Monitor fluid intake.",
    },
    ("metformin", "sitagliptin"): {
        "severity": "LOW",
        "description": "Approved combination (Janumet). Generally well tolerated.",
    },
    ("amlodipine", "atorvastatin"): {
        "severity": "LOW",
        "description": "Common combination (Amlodac-AT). Monitor for muscle pain.",
    },
    ("telmisartan", "potassium supplements"): {
        "severity": "MODERATE",
        "description": "Risk of hyperkalemia. Monitor potassium levels.",
    },
    ("aspirin", "clopidogrel"): {
        "severity": "MODERATE",
        "description": "Increased bleeding risk. Usually used together post-cardiac events under supervision.",
    },
    ("pioglitazone", "insulin"): {
        "severity": "MODERATE",
        "description": "Increased risk of weight gain and fluid retention. Monitor for edema.",
    },
    ("teneligliptin", "metformin"): {
        "severity": "LOW",
        "description": "Common approved combination. Well tolerated.",
    },
    ("voglibose", "metformin"): {
        "severity": "LOW",
        "description": "Complementary action. GI side effects may increase initially.",
    },
}

# Common Indian brand to generic mapping
BRAND_TO_GENERIC = {
    # Diabetes medications
    "glycomet": "metformin",
    "glucophage": "metformin",
    "obimet": "metformin",
    "cetapin": "metformin",
    "amaryl": "glimepiride",
    "glimisave": "glimepiride",
    "glimy": "glimepiride",
    "glycomet gp": "metformin + glimepiride",
    "amaryl m": "metformin + glimepiride",
    "januvia": "sitagliptin",
    "istavel": "sitagliptin",
    "janumet": "metformin + sitagliptin",
    "istamet": "metformin + sitagliptin",
    "jardiance": "empagliflozin",
    "forxiga": "dapagliflozin",
    "volix": "voglibose",
    "vobose": "voglibose",
    "tenepure": "teneligliptin",
    "ziten": "teneligliptin",
    "pioz": "pioglitazone",
    "lantus": "insulin glargine",
    "basalog": "insulin glargine",
    "novorapid": "insulin aspart",
    "actrapid": "insulin regular",
    "mixtard": "insulin premixed",
    "diamicron": "gliclazide",
    "glizid": "gliclazide",
    # Common co-prescribed medications
    "ecosprin": "aspirin",
    "clopivas": "clopidogrel",
    "atorva": "atorvastatin",
    "storvas": "atorvastatin",
    "rosulip": "rosuvastatin",
    "rozavel": "rosuvastatin",
    "telma": "telmisartan",
    "telmikind": "telmisartan",
    "amlodac": "amlodipine",
    "stamlo": "amlodipine",
    "ramistar": "ramipril",
    "cardace": "ramipril",
    "pan": "pantoprazole",
    "pantop": "pantoprazole",
    "thyronorm": "levothyroxine",
    "eltroxin": "levothyroxine",
    "shelcal": "calcium + vitamin d3",
    "neurobion": "vitamin b complex",
    "mecobalamin": "methylcobalamin",
    "methycobal": "methylcobalamin",
}

# Drug class information
DRUG_CLASSES = {
    "metformin": {"class": "Biguanide", "purpose": "Reduces glucose production by liver, improves insulin sensitivity"},
    "glimepiride": {"class": "Sulfonylurea", "purpose": "Stimulates pancreas to produce more insulin"},
    "gliclazide": {"class": "Sulfonylurea", "purpose": "Stimulates insulin secretion from pancreas"},
    "sitagliptin": {"class": "DPP-4 Inhibitor", "purpose": "Helps body produce more insulin when needed"},
    "teneligliptin": {"class": "DPP-4 Inhibitor", "purpose": "Enhances natural insulin production after meals"},
    "empagliflozin": {"class": "SGLT2 Inhibitor", "purpose": "Removes excess sugar through urine, heart protective"},
    "dapagliflozin": {"class": "SGLT2 Inhibitor", "purpose": "Removes excess sugar via kidneys, reduces heart/kidney risk"},
    "voglibose": {"class": "Alpha-glucosidase Inhibitor", "purpose": "Slows carbohydrate digestion, reduces post-meal sugar spikes"},
    "pioglitazone": {"class": "Thiazolidinedione", "purpose": "Improves body's sensitivity to insulin"},
    "insulin glargine": {"class": "Long-acting Insulin", "purpose": "Provides steady background insulin throughout the day"},
    "insulin aspart": {"class": "Rapid-acting Insulin", "purpose": "Covers blood sugar spikes after meals"},
    "aspirin": {"class": "Antiplatelet", "purpose": "Prevents blood clots, reduces heart attack/stroke risk"},
    "atorvastatin": {"class": "Statin", "purpose": "Lowers cholesterol levels, reduces cardiovascular risk"},
    "rosuvastatin": {"class": "Statin", "purpose": "Lowers LDL cholesterol and triglycerides"},
    "telmisartan": {"class": "ARB (Angiotensin Receptor Blocker)", "purpose": "Lowers blood pressure, protects kidneys"},
    "amlodipine": {"class": "Calcium Channel Blocker", "purpose": "Relaxes blood vessels, lowers blood pressure"},
    "ramipril": {"class": "ACE Inhibitor", "purpose": "Lowers blood pressure, protects heart and kidneys"},
    "pantoprazole": {"class": "Proton Pump Inhibitor", "purpose": "Reduces stomach acid, protects stomach lining"},
    "levothyroxine": {"class": "Thyroid Hormone", "purpose": "Replaces thyroid hormone in hypothyroidism"},
    "methylcobalamin": {"class": "Vitamin B12", "purpose": "Supports nerve health, important for neuropathy"},
}


class PrescriptionAnalyzer:
    """Analyzes prescriptions for safety, interactions, and provides explanations."""

    def __init__(self):
        self.interactions_db = DRUG_INTERACTIONS
        self.brand_map = BRAND_TO_GENERIC
        self.drug_classes = DRUG_CLASSES

    def parse_prescription(self, text: str) -> list:
        """Parse prescription text into structured medication entries."""
        medications = []
        lines = text.strip().split("\n")

        for line in lines:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("-" * 3):
                continue

            med = self._parse_medication_line(line)
            if med:
                medications.append(med)

        return medications

    def _parse_medication_line(self, line: str) -> Optional[dict]:
        """Parse a single medication line."""
        # Remove numbering like "1.", "1)", etc.
        line = re.sub(r"^\d+[\.\)]\s*", "", line).strip()
        if not line:
            return None

        # Try to extract components
        parts = re.split(r"\s*[-–]\s*|\s*,\s*|\s+(?=\d+\s*mg|\d+\s*ml|\d+\s*unit)", line, maxsplit=1)

        name = parts[0].strip()
        details = parts[1].strip() if len(parts) > 1 else ""

        # Look up generic name
        name_lower = name.lower().strip()
        generic = self.brand_map.get(name_lower, name_lower)

        # Extract dosage
        dose_match = re.search(r"(\d+\.?\d*)\s*(mg|ml|mcg|units?|iu)", line, re.IGNORECASE)
        dosage = dose_match.group(0) if dose_match else ""

        # Extract frequency
        freq_patterns = {
            r"\bOD\b|\bonce\s+daily\b|\b1\s*x\s*1\b": "Once Daily",
            r"\bBD\b|\bBID\b|\btwice\s+daily\b|\b1\s*x\s*2\b": "Twice Daily",
            r"\bTID\b|\bTDS\b|\bthrice\s+daily\b|\b1\s*x\s*3\b": "Three Times Daily",
            r"\bQID\b|\b1\s*x\s*4\b": "Four Times Daily",
            r"\bHS\b|\bat\s+night\b|\bbedtime\b": "At Bedtime",
            r"\bSOS\b|\bas\s+needed\b|\bPRN\b": "As Needed",
            r"\bbefore\s+(breakfast|meal|food)\b|\bAC\b": "Before Meals",
            r"\bafter\s+(breakfast|meal|food)\b|\bPC\b": "After Meals",
        }

        frequency = ""
        for pattern, freq_text in freq_patterns.items():
            if re.search(pattern, line, re.IGNORECASE):
                frequency = freq_text
                break

        return {
            "brand_name": name,
            "generic_name": generic,
            "dosage": dosage,
            "frequency": frequency,
            "raw_text": line,
        }

    def check_interactions(self, medications: list) -> list:
        """Check for drug-drug interactions among prescribed medications."""
        interactions_found = []
        generics = [med["generic_name"].lower() for med in medications]

        # Check combination drugs (split them)
        expanded_generics = []
        for g in generics:
            if "+" in g:
                expanded_generics.extend([part.strip() for part in g.split("+")])
            else:
                expanded_generics.append(g)

        # Check each pair
        for i in range(len(expanded_generics)):
            for j in range(i + 1, len(expanded_generics)):
                drug1 = expanded_generics[i]
                drug2 = expanded_generics[j]
                # Check both orderings
                key1 = (drug1, drug2)
                key2 = (drug2, drug1)
                interaction = self.interactions_db.get(key1) or self.interactions_db.get(key2)
                if interaction:
                    interactions_found.append({
                        "drug1": drug1,
                        "drug2": drug2,
                        **interaction,
                    })

        return interactions_found

    def get_drug_info(self, medication: dict) -> dict:
        """Get detailed information about a drug."""
        generic = medication["generic_name"].lower()
        # Handle combination drugs
        components = [g.strip() for g in generic.split("+")]
        info_list = []
        for comp in components:
            if comp in self.drug_classes:
                info_list.append({
                    "name": comp.title(),
                    **self.drug_classes[comp],
                })
            else:
                info_list.append({
                    "name": comp.title(),
                    "class": "Unknown",
                    "purpose": "Information not in local database",
                })
        return info_list

    def analyze_full_prescription(self, prescription_text: str) -> str:
        """Perform complete prescription analysis and return formatted report."""
        medications = self.parse_prescription(prescription_text)

        if not medications:
            return "Could not parse any medications from the provided prescription."

        report = []
        report.append("=" * 65)
        report.append("       PRESCRIPTION ANALYSIS REPORT")
        report.append("=" * 65)
        report.append("")

        # List all medications with explanations
        report.append("--- Medications Identified ---")
        report.append("")
        for i, med in enumerate(medications, 1):
            report.append(f"  {i}. {med['brand_name']}")
            report.append(f"     Generic: {med['generic_name'].title()}")
            if med["dosage"]:
                report.append(f"     Dosage:  {med['dosage']}")
            if med["frequency"]:
                report.append(f"     Timing:  {med['frequency']}")

            # Drug class info
            drug_info = self.get_drug_info(med)
            for info in drug_info:
                report.append(f"     Class:   {info['class']}")
                report.append(f"     Purpose: {info['purpose']}")
            report.append("")

        # Check interactions
        interactions = self.check_interactions(medications)
        report.append("--- Drug Interactions Check ---")
        if interactions:
            for inter in interactions:
                severity_icon = {"HIGH": "!!!", "MODERATE": "!!", "LOW": "!"}.get(
                    inter["severity"], "?"
                )
                report.append(
                    f"  [{severity_icon}] {inter['drug1'].title()} + {inter['drug2'].title()}"
                )
                report.append(f"      Severity: {inter['severity']}")
                report.append(f"      Note: {inter['description']}")
                report.append("")
        else:
            report.append("  No significant interactions found in local database.")
            report.append("  Note: Always consult a pharmacist for comprehensive interaction check.")
        report.append("")

        # Prescription quality indicators
        report.append("--- General Notes ---")
        med_count = len(medications)
        if med_count > 8:
            report.append(
                "  Warning: Polypharmacy detected (>8 medications). "
                "Review with doctor to minimize unnecessary medications."
            )
        has_diabetes_med = any(
            any(
                dm in med["generic_name"].lower()
                for dm in ["metformin", "glimepiride", "insulin", "sitagliptin",
                           "teneligliptin", "empagliflozin", "voglibose", "pioglitazone",
                           "dapagliflozin", "gliclazide"]
            )
            for med in medications
        )
        if has_diabetes_med:
            report.append("  Diabetes medications detected — regular blood sugar monitoring essential.")
            report.append("  Keep glucose tablets/sugar handy for hypoglycemia emergencies.")

        report.append("")
        report.append("  DISCLAIMER: This is an automated analysis. Always consult your")
        report.append("  doctor or pharmacist for professional medication review.")
        report.append("=" * 65)

        return "\n".join(report)
