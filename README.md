# Market Basket Analysis

## Project Overview
This project analyzes retail transaction data using Market Basket Analysis.
It identifies products frequently purchased together and generates
product recommendations using association rules.

## Objectives
- Analyze customer purchasing patterns.
- Generate association rules.
- Evaluate rules using Support, Confidence and Lift.
- Generate product recommendations.
- Rank recommendations using revenue-weighted scoring.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- MLxtend
- FastAPI
- HTML, CSS and JavaScript

## Methodology
1. Data loading and preprocessing.
2. Transaction preparation.
3. Frequent itemset generation.
4. Association rule generation.
5. Revenue-weighted evaluation.
6. API and frontend integration.

## Evaluation Metrics
- Support
- Confidence
- Lift
- Revenue-weighted score

Note: Revenue-weighted score is a revenue-based proxy,
not actual profit-based evaluation, because product cost
and profit-margin data are not available.

## API Endpoints
- GET / : API status
- GET /products : Product list
- POST /recommend : Product recommendations

## Run the Project

### Install dependencies
pip install -r requirements.txt

### Start backend
python3 -m uvicorn app:app --reload --port 8000

### Start frontend
python3 -m http.server 5500

Open in browser:
http://127.0.0.1:5500/index.html

API documentation:
http://127.0.0.1:8000/docs

## Project Outputs
- Association rules
- Revenue-weighted recommendations
- Product revenue analysis
- Association rules visualization
- Market basket analysis dashboard
