from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

market_df = pd.read_csv("data/market_data.csv")
transport_df = pd.read_csv("data/transport_data.csv")
history_df = pd.read_csv("data/historical_prices.csv")


def compute_comparison(crop: str, location: str, quantity: int):
    crops = ["onion", "tomato", "rice"]
    locations = ["mysore", "bangalore", "mandya"]

    crop = crop if crop in crops else None
    location = location if location in locations else None

    result = None
    comparison = []

    if crop and location:
        crop_rows = market_df[market_df["Crop"].str.lower() == crop]

        best_profit = -999999

        for _, row in crop_rows.iterrows():
            market = row["Market"]

            transport_row = transport_df[
                (transport_df["FarmerLocation"].str.lower() == location)
                & (transport_df["Market"] == market)
            ]

            if transport_row.empty:
                continue

            distance = transport_row.iloc[0]["Distance"]
            transport = transport_row.iloc[0]["TransportCost"]
            price = row["Price"]

            trend = history_df[history_df["Crop"].str.lower() == crop].iloc[0]["Trend"]

            trend_bonus = 100 if trend == "Increasing" else 0

            demand_bonus = 0
            if row["Demand"] == "High":
                demand_bonus = 100
            elif row["Demand"] == "Medium":
                demand_bonus = 50

            profit = price - transport + trend_bonus + demand_bonus
            total_profit = profit * quantity

            comparison.append(
                {
                    "market": market,
                    "price": price,
                    "transport": transport,
                    "distance": distance,
                    "profit": total_profit,
                    "trend": trend,
                }
            )

            if total_profit > best_profit:
                best_profit = total_profit
                result = {
                    "crop": crop.title(),
                    "market": market,
                    "district": row["District"],
                    "price": price,
                    "unit": row["Unit"],
                    "demand": row["Demand"],
                    "trend": trend,
                    "distance": distance,
                    "transport": transport,
                    "quantity": quantity,
                    "profit": total_profit,
                    "recommendation": f"{market} is recommended because it provides higher profit, lower transport cost, and favorable market trends.",
                    "location": location.title(),
                }

    return result, comparison


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    query = request.form["query"].lower()
    quantity = int(request.form["quantity"])

    crops = ["onion", "tomato", "rice"]
    locations = ["mysore", "bangalore", "mandya"]

    crop = next((c for c in crops if c in query), None)
    location = next((l for l in locations if l in query), None)

    result = None
    comparison = []
    if crop and location:
        result, comparison = compute_comparison(crop=crop, location=location, quantity=quantity)

    return render_template(
        "result.html",
        result=result,
        comparison=comparison
    )


@app.route("/compare", methods=["GET"])
def compare():
    crop = request.args.get("crop", "").lower().strip()
    location = request.args.get("location", "").lower().strip()
    quantity = int(request.args.get("quantity", "1"))

    result, comparison = compute_comparison(crop=crop, location=location, quantity=quantity)

    result_heading = None
    if crop and location:
        result_heading = {
            "crop": crop.title(),
            "quantity": quantity,
            "location": location.title(),
        }

    return render_template(
        "compare.html",
        comparison=comparison,
        result_heading=result_heading,
    )




if __name__ == "__main__":
    app.run(debug=True)

