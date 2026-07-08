import pandas as pd
import numpy as np

def generate_saudi_regions_data():
    regions = [
        {"name": "Riyadh", "nameAr": "الرياض", "lat": 24.7136, "lon": 46.6753},
        {"name": "Al Qassim", "nameAr": "القصيم", "lat": 26.3260, "lon": 43.9750},
        {"name": "Al Jouf", "nameAr": "الجوف", "lat": 29.8886, "lon": 39.3299},
        {"name": "Tabuk", "nameAr": "تبوك", "lat": 28.3838, "lon": 36.5550},
        {"name": "Hail", "nameAr": "حائل", "lat": 27.5114, "lon": 41.7208},
        {"name": "Aseer", "nameAr": "عسير", "lat": 18.2164, "lon": 42.5053},
        {"name": "Najran", "nameAr": "نجران", "lat": 17.4920, "lon": 44.1277},
        {"name": "Al Madinah", "nameAr": "المدينة المنورة", "lat": 24.5247, "lon": 39.5692},
        {"name": "Makkah", "nameAr": "مكة المكرمة", "lat": 21.3891, "lon": 39.8579},
        {"name": "Eastern Province", "nameAr": "المنطقة الشرقية", "lat": 26.4207, "lon": 50.0888},
    ]

    np.random.seed(42)
    data = []

    for region in regions:
        for year in range(2018, 2026):
            rainfall = np.random.uniform(50, 350)
            temperature = np.random.uniform(28, 45)
            groundwater = np.random.uniform(20, 85)
            soil_quality = np.random.uniform(0.3, 0.9)

            yield_wheat = max(0, (rainfall * 0.8 + groundwater * 0.5 - temperature * 0.3 + soil_quality * 100) * np.random.uniform(0.85, 1.15))
            yield_dates = max(0, (groundwater * 0.9 + temperature * 0.2 + soil_quality * 80) * np.random.uniform(0.85, 1.15))
            yield_vegetables = max(0, (rainfall * 0.6 + groundwater * 0.7 - temperature * 0.4 + soil_quality * 90) * np.random.uniform(0.85, 1.15))

            water_stress = max(0, min(100, 100 - (groundwater * 0.6 + rainfall * 0.1)))

            data.append({
                "region": region["name"],
                "regionAr": region["nameAr"],
                "lat": region["lat"],
                "lon": region["lon"],
                "year": year,
                "rainfall_mm": round(rainfall, 1),
                "temperature_c": round(temperature, 1),
                "groundwater_level": round(groundwater, 1),
                "soil_quality": round(soil_quality, 3),
                "yield_wheat_tons": round(yield_wheat, 1),
                "yield_dates_tons": round(yield_dates, 1),
                "yield_vegetables_tons": round(yield_vegetables, 1),
                "water_stress_index": round(water_stress, 1),
            })

    return pd.DataFrame(data)


def get_risk_level(water_stress):
    if water_stress >= 75:
        return "Critical", "#FF4444"
    elif water_stress >= 50:
        return "High", "#FF8C00"
    elif water_stress >= 25:
        return "Moderate", "#FFD700"
    else:
        return "Low", "#00CC44"


def get_irrigation_recommendation(region_data):
    latest = region_data.iloc[-1]
    recommendations = []

    if latest["water_stress_index"] >= 75:
        recommendations.append("URGENT: Switch to drip irrigation immediately to reduce water consumption by up to 50%.")
        recommendations.append("Consider reducing cultivated area by 20-30% this season.")
        recommendations.append("Prioritize drought-resistant crops such as dates and barley.")
    elif latest["water_stress_index"] >= 50:
        recommendations.append("Optimize irrigation scheduling — water early morning or late evening to reduce evaporation.")
        recommendations.append("Install soil moisture sensors to avoid over-irrigation.")
        recommendations.append("Rotate crops to restore soil quality and reduce water demand.")
    elif latest["water_stress_index"] >= 25:
        recommendations.append("Water stress is moderate. Monitor groundwater levels weekly.")
        recommendations.append("Consider rainwater harvesting systems for supplemental irrigation.")
        recommendations.append("Maintain current crop diversity — conditions are manageable.")
    else:
        recommendations.append("Water conditions are favorable. Good season for crop diversification.")
        recommendations.append("Consider expanding date palm or vegetable cultivation.")
        recommendations.append("Store excess water in underground cisterns for dry season use.")

    return recommendations