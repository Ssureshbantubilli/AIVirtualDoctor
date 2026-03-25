"""
Doctor Recommendation Module
Scrapes Practo for local doctors based on specialization, city, ratings, and reputation.
Provides ranked recommendations for Indian patients.
"""
import requests
from bs4 import BeautifulSoup
from dataclasses import dataclass, field
from typing import Optional
import json
import time
import re


@dataclass
class DoctorInfo:
    """Represents a doctor's profile."""
    name: str = ""
    specialization: str = ""
    experience_years: int = 0
    qualification: str = ""
    clinic_name: str = ""
    locality: str = ""
    city: str = ""
    rating: float = 0.0
    num_reviews: int = 0
    consultation_fee: str = ""
    profile_url: str = ""
    availability: str = ""
    services: list = field(default_factory=list)
    recommendation_score: float = 0.0


class DoctorRecommender:
    """Scrapes and recommends doctors from Practo based on patient needs."""

    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,hi;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
    }

    SPECIALIZATION_MAP = {
        "diabetologist": "diabetologist",
        "endocrinologist": "endocrinologist",
        "general physician": "general-physician",
        "dietitian": "dietitian-nutritionist",
        "nutritionist": "dietitian-nutritionist",
        "ophthalmologist": "ophthalmologist",
        "eye doctor": "ophthalmologist",
        "nephrologist": "nephrologist",
        "kidney doctor": "nephrologist",
        "cardiologist": "cardiologist",
        "heart doctor": "cardiologist",
        "podiatrist": "podiatrist",
        "foot doctor": "podiatrist",
        "dermatologist": "dermatologist",
        "neurologist": "neurologist",
        "orthopedist": "orthopedist",
        "urologist": "urologist",
        "gynecologist": "gynecologist",
    }

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
        self.cached_results = {}

    def search_doctors(
        self,
        city: str,
        specialization: str,
        max_results: int = 10,
    ) -> list:
        """
        Search for doctors on Practo.

        Args:
            city: Indian city name (e.g., 'hyderabad', 'mumbai')
            specialization: Medical specialization
            max_results: Maximum number of results to return

        Returns:
            List of DoctorInfo objects sorted by recommendation score
        """
        city_slug = city.lower().strip().replace(" ", "-")
        spec_slug = self._get_specialization_slug(specialization)

        # Build Practo search URL
        url = f"https://www.practo.com/{city_slug}/doctor/{spec_slug}"

        cache_key = f"{city_slug}_{spec_slug}"
        if cache_key in self.cached_results:
            return self.cached_results[cache_key][:max_results]

        doctors = []
        try:
            response = self.session.get(url, timeout=15)
            if response.status_code == 200:
                doctors = self._parse_practo_results(response.text, city)
            else:
                print(f"  [Info] Practo returned status {response.status_code}. Trying alternative URL...")
                # Try alternative URL format
                alt_url = f"https://www.practo.com/search/doctors?results_type=doctor&q=%5B%7B%22word%22%3A%22{specialization}%22%2C%22autocompleted%22%3Atrue%2C%22category%22%3A%22subspeciality%22%7D%5D&city={city_slug}"
                response = self.session.get(alt_url, timeout=15)
                if response.status_code == 200:
                    doctors = self._parse_practo_search_results(response.text, city)

        except requests.exceptions.ConnectionError:
            print("  [Error] Could not connect to Practo. Check your internet connection.")
            return self._get_fallback_doctors(city, specialization)
        except requests.exceptions.Timeout:
            print("  [Error] Request timed out. Practo might be slow. Using cached/fallback data.")
            return self._get_fallback_doctors(city, specialization)
        except Exception as e:
            print(f"  [Error] Unexpected error: {str(e)}")
            return self._get_fallback_doctors(city, specialization)

        # Calculate recommendation scores
        for doc in doctors:
            doc.recommendation_score = self._calculate_score(doc)

        # Sort by recommendation score
        doctors.sort(key=lambda d: d.recommendation_score, reverse=True)

        # Cache results
        self.cached_results[cache_key] = doctors

        return doctors[:max_results]

    def _parse_practo_results(self, html: str, city: str) -> list:
        """Parse Practo doctor listing page."""
        doctors = []
        soup = BeautifulSoup(html, "html.parser")

        # Practo uses various card structures — try multiple selectors
        doctor_cards = soup.select("div.info-section") or soup.select("div.listing-doctor-card") or soup.select("div[data-qa-id='doctor_card']")

        for card in doctor_cards:
            doc = DoctorInfo()
            doc.city = city.title()

            # Name
            name_el = (
                card.select_one("a[data-qa-id='doctor_name']")
                or card.select_one("h2.doctor-name")
                or card.select_one("a.info-section__name")
            )
            if name_el:
                doc.name = name_el.get_text(strip=True)

            # Specialization
            spec_el = (
                card.select_one("span[data-qa-id='doctor_specialisation']")
                or card.select_one("div.info-section__speciality")
            )
            if spec_el:
                doc.specialization = spec_el.get_text(strip=True)

            # Experience
            exp_el = (
                card.select_one("span[data-qa-id='doctor_experience']")
                or card.select_one("div.info-section__experience")
            )
            if exp_el:
                exp_text = exp_el.get_text(strip=True)
                exp_match = re.search(r"(\d+)", exp_text)
                if exp_match:
                    doc.experience_years = int(exp_match.group(1))

            # Qualification
            qual_el = card.select_one("span.info-section__qualification") or card.select_one("p.info-section__qualification")
            if qual_el:
                doc.qualification = qual_el.get_text(strip=True)

            # Clinic / Locality
            loc_el = (
                card.select_one("span[data-qa-id='practice_locality']")
                or card.select_one("span.info-section__locality")
            )
            if loc_el:
                doc.locality = loc_el.get_text(strip=True)

            clinic_el = card.select_one("span[data-qa-id='doctor_clinic_name']")
            if clinic_el:
                doc.clinic_name = clinic_el.get_text(strip=True)

            # Rating
            rating_el = (
                card.select_one("span[data-qa-id='doctor_recommendation']")
                or card.select_one("span.common__star-rating__value")
            )
            if rating_el:
                rating_text = rating_el.get_text(strip=True).replace("%", "")
                try:
                    val = float(rating_text)
                    doc.rating = val if val <= 5 else val / 20  # Convert % to 5-star
                except ValueError:
                    pass

            # Number of reviews/votes
            votes_el = card.select_one("span[data-qa-id='doctor_recommendation_count']")
            if votes_el:
                votes_text = votes_el.get_text(strip=True)
                votes_match = re.search(r"(\d+)", votes_text)
                if votes_match:
                    doc.num_reviews = int(votes_match.group(1))

            # Consultation fee
            fee_el = (
                card.select_one("span[data-qa-id='consultation_fee']")
                or card.select_one("span.info-section__fee")
            )
            if fee_el:
                doc.consultation_fee = fee_el.get_text(strip=True)

            # Profile URL
            link_el = card.select_one("a[href*='/doctor/']")
            if link_el and link_el.get("href"):
                href = link_el["href"]
                doc.profile_url = href if href.startswith("http") else f"https://www.practo.com{href}"

            if doc.name:
                doctors.append(doc)

        return doctors

    def _parse_practo_search_results(self, html: str, city: str) -> list:
        """Parse Practo search results page (alternative format)."""
        # Reuse the same parser — Practo uses similar structures
        return self._parse_practo_results(html, city)

    def _calculate_score(self, doctor: DoctorInfo) -> float:
        """
        Calculate a recommendation score (0-100) based on multiple factors.

        Weights:
        - Rating: 35%
        - Experience: 25%
        - Number of reviews: 20%
        - Has qualification info: 10%
        - Has clinic info: 10%
        """
        score = 0.0

        # Rating score (0-35)
        if doctor.rating > 0:
            if doctor.rating <= 5:
                score += (doctor.rating / 5) * 35
            else:
                score += (doctor.rating / 100) * 35

        # Experience score (0-25)
        if doctor.experience_years > 0:
            exp_score = min(doctor.experience_years / 30, 1.0) * 25
            score += exp_score

        # Review volume score (0-20)
        if doctor.num_reviews > 0:
            review_score = min(doctor.num_reviews / 200, 1.0) * 20
            score += review_score

        # Qualification bonus (0-10)
        if doctor.qualification:
            score += 10

        # Clinic info bonus (0-10)
        if doctor.clinic_name or doctor.locality:
            score += 10

        return round(score, 1)

    def _get_specialization_slug(self, specialization: str) -> str:
        """Convert specialization to Practo URL slug."""
        spec_lower = specialization.lower().strip()
        return self.SPECIALIZATION_MAP.get(spec_lower, spec_lower.replace(" ", "-"))

    def _get_fallback_doctors(self, city: str, specialization: str) -> list:
        """Return a message indicating live data couldn't be fetched."""
        print(f"\n  [Fallback] Unable to fetch live data from Practo.")
        print(f"  To find {specialization}s in {city.title()}, please visit:")
        print(f"  https://www.practo.com/{city.lower()}/doctor/{self._get_specialization_slug(specialization)}")
        print(f"  Or search on Google: 'best {specialization} in {city} practo'\n")
        return []

    def format_doctor_list(self, doctors: list) -> str:
        """Format doctor list as a readable report."""
        if not doctors:
            return "No doctors found. Please try a different city or specialization."

        lines = []
        lines.append("=" * 65)
        lines.append("       RECOMMENDED DOCTORS")
        lines.append("=" * 65)
        lines.append("")

        for i, doc in enumerate(doctors, 1):
            lines.append(f"  #{i} {doc.name}")
            lines.append(f"     Score: {doc.recommendation_score}/100")
            if doc.specialization:
                lines.append(f"     Specialization: {doc.specialization}")
            if doc.qualification:
                lines.append(f"     Qualification:  {doc.qualification}")
            if doc.experience_years:
                lines.append(f"     Experience:     {doc.experience_years} years")
            if doc.rating:
                rating_display = f"{doc.rating}" if doc.rating <= 5 else f"{doc.rating}%"
                lines.append(f"     Rating:         {rating_display} ({doc.num_reviews} reviews)")
            if doc.clinic_name:
                lines.append(f"     Clinic:         {doc.clinic_name}")
            if doc.locality:
                lines.append(f"     Location:       {doc.locality}, {doc.city}")
            if doc.consultation_fee:
                lines.append(f"     Fee:            {doc.consultation_fee}")
            if doc.profile_url:
                lines.append(f"     Profile:        {doc.profile_url}")
            lines.append("")

        lines.append("-" * 65)
        lines.append("  Scores are based on ratings, experience, reviews, and profile completeness.")
        lines.append("  Always verify doctor credentials before booking an appointment.")
        lines.append("=" * 65)

        return "\n".join(lines)

    def get_specialist_for_condition(self, condition: str) -> list:
        """Suggest which specialists to consult for a given condition."""
        condition_specialist_map = {
            "diabetes": ["Diabetologist", "Endocrinologist", "General Physician"],
            "type 1 diabetes": ["Endocrinologist", "Diabetologist"],
            "type 2 diabetes": ["Diabetologist", "Endocrinologist", "General Physician"],
            "gestational diabetes": ["Endocrinologist", "Gynecologist"],
            "diabetic retinopathy": ["Ophthalmologist", "Retina Specialist"],
            "diabetic nephropathy": ["Nephrologist", "Diabetologist"],
            "diabetic neuropathy": ["Neurologist", "Diabetologist"],
            "diabetic foot": ["Podiatrist", "General Surgeon", "Diabetologist"],
            "high blood sugar": ["Diabetologist", "Endocrinologist", "General Physician"],
            "insulin resistance": ["Endocrinologist", "Diabetologist"],
            "weight management": ["Dietitian/Nutritionist", "Endocrinologist"],
            "nutrition": ["Dietitian/Nutritionist"],
            "heart disease": ["Cardiologist"],
            "high blood pressure": ["Cardiologist", "General Physician"],
            "kidney problem": ["Nephrologist"],
            "eye problem": ["Ophthalmologist"],
            "thyroid": ["Endocrinologist"],
            "cholesterol": ["Cardiologist", "General Physician"],
        }

        condition_lower = condition.lower()
        for key, specialists in condition_specialist_map.items():
            if key in condition_lower or condition_lower in key:
                return specialists

        return ["General Physician"]
