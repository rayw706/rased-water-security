Rased — راصد
Saudi Arabia Water and Food Security Intelligence Platform

---

Why I Built This

Saudi Arabia sits on one of the most water-scarce landscapes on earth. The Kingdom extracts groundwater faster than it recharges, imports over 80% of its food, and faces rising temperatures that strain both agriculture and water reserves year after year.

I built Rased because I wanted to understand what an AI-powered early warning system for this problem would actually look like — not as a concept paper, but as working software. If a regional agricultural officer could open a dashboard and immediately see where groundwater stress is critical, which crops are at risk, and what to do about it, that is a tool worth building.

Rased means "observer" or "monitor" in Arabic. That is exactly what it does.

---

What It Does

National Overview
A live dashboard showing water stress levels, groundwater availability, and crop yields across all 10 major Saudi regions. Color-coded risk levels make critical areas immediately visible without digging through data.

Region Deep Dive
Select any region and see an 8-year history of groundwater levels, water stress trends, rainfall patterns, and crop yield performance across wheat, dates, and vegetables — the three most strategically important crops in the Kingdom.

AI Yield and Water Stress Prediction
Adjust four environmental parameters — rainfall, temperature, groundwater level, and soil quality — and get instant AI predictions for crop yields and water stress. Built on Random Forest models trained on synthetic data modeled after real Saudi regional patterns. Model performance metrics included for transparency.

Smart Irrigation Advisor
The most practical tab. Based on the current water stress index for your selected region, the system generates specific, actionable recommendations — from switching to drip irrigation, to crop rotation advice, to when to reduce cultivated area. No generic advice.

---

Tech Stack

Language: Python 3
Dashboard: Streamlit
Machine Learning: Scikit-learn (Random Forest Regressor)
Visualization: Plotly, Matplotlib
Data: Synthetic dataset modeled on real Saudi regional agricultural and hydrological patterns
No API key required — all models run locally

---

How to Run

1. Clone the repository:

git clone https://github.com/rayw706/rased.git
cd rased

2. Create and activate virtual environment:

python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies:

pip install streamlit pandas numpy scikit-learn matplotlib plotly

4. Run the app:

streamlit run app.py

5. Open in browser:

http://localhost:8501

No API key needed. Everything runs locally on your machine.

---

Project Structure

rased/
├── app.py                    Main Streamlit application
├── assets/
│   └── rased_logo.png        Platform logo
├── src/
│   ├── data_generator.py     Synthetic dataset generation for 10 Saudi regions
│   ├── predictor.py          Random Forest models for yield and water stress
│   └── visualizer.py         Plotly charts and map visualizations
└── README.md

---

Vision 2030 Alignment

Water security and food security are explicitly named pillars of Saudi Vision 2030. The Kingdom has committed to reducing its dependence on groundwater, expanding precision agriculture, and building early warning systems for environmental risk.

Rased is a direct response to all three:

It monitors groundwater depletion at the regional level, the single biggest water risk in Saudi Arabia.

It supports precision agriculture by giving farmers and planners predictive tools rather than historical averages.

It functions as an early warning system, surfacing critical risk before it becomes a crisis.

SDAIA and the Ministry of Environment, Water and Agriculture have both identified AI-powered environmental monitoring as a national priority. This project demonstrates what that looks like in practice.

---

What I Would Build Next

Integration with NASA POWER satellite climate data for real environmental inputs
Arabic language interface for farmer accessibility
Mobile-responsive design for field use
Connection to Ministry of Agriculture crop reporting APIs
Expansion to include livestock water demand modeling

---

About

Built by Raghad Saleem Almutairi
AI Track, Computer Science — Al Majmaah University

This is part of a portfolio of AI projects built around real problems in the Saudi context. If you work in environmental technology, precision agriculture, or Vision 2030 digital transformation and want to connect, find me on LinkedIn: linkedin.com/in/raghad-almut7airi-a3693b410

Rased means observer in Arabic. The land has always been telling us what it needs. We just needed to learn how to listen.