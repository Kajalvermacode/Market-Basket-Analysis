
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import json
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="Market Basket Recommendation API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Load association rules
with open("association_rules_fixed.json", "r") as file:
    rules = json.load(file)

class ProductRequest(BaseModel):
    product_ids: list[str]

@app.get("/")
def home():
    return {"message": "Market Basket API is running"}
@app.get("/products")
def get_products():
    products = set()

    for rule in rules:
        products.update(rule.get("antecedents", []))
        products.update(rule.get("consequents", []))

    return {"products": sorted(products)}
@app.post("/recommend")
def recommend_products(request: ProductRequest):

    selected_products = set(request.product_ids)
    recommendations = []

    for rule in rules:

        antecedents = set(rule["antecedents"])
        consequents = rule["consequents"]

        if antecedents.issubset(selected_products):

            for product in consequents:
                if product not in selected_products:
                    recommendations.append({
                        "product": product,
                        "confidence": rule["confidence"],
                        "lift": rule["lift"]
                    })

    recommendations.sort(
        key=lambda x: x["confidence"],
        reverse=True
    )

    return {
        "input_products": request.product_ids,
        "recommendations": recommendations[:10]
    }
