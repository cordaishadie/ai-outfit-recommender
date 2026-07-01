from pathlib import Path
import sys

from flask import Flask, render_template, request

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from src.recommender import build_complete_outfit, recommend_items


app = Flask(__name__)


STYLE_OPTIONS = ["minimal", "streetwear", "soft glam", "business casual", "athleisure", "classy", "trendy"]
OCCASION_OPTIONS = ["brunch", "work", "date night", "class", "gym", "errands", "church", "travel"]
SEASON_OPTIONS = ["spring", "summer", "fall", "winter"]
WEATHER_OPTIONS = ["hot", "warm", "cool", "cold", "rainy"]
COLOR_OPTIONS = ["black", "white", "cream", "brown", "pink", "blue", "green", "gray", "denim", "gold", "navy"]


@app.route("/", methods=["GET", "POST"])
def index():
    selected_preferences = {
        "preferred_style": "soft glam",
        "occasion": "brunch",
        "season": "spring",
        "weather": "warm",
        "preferred_color": "cream",
    }

    recommendations = None
    complete_outfit = None

    if request.method == "POST":
        selected_preferences = {
            "preferred_style": request.form.get("preferred_style", "soft glam"),
            "occasion": request.form.get("occasion", "brunch"),
            "season": request.form.get("season", "spring"),
            "weather": request.form.get("weather", "warm"),
            "preferred_color": request.form.get("preferred_color", "cream"),
        }

    recommendations_df = recommend_items(**selected_preferences, top_n=10)
    complete_outfit_df = build_complete_outfit(recommendations_df)

    recommendations = recommendations_df.head(10).to_dict(orient="records")
    complete_outfit = complete_outfit_df.to_dict(orient="records")

    return render_template(
        "index.html",
        style_options=STYLE_OPTIONS,
        occasion_options=OCCASION_OPTIONS,
        season_options=SEASON_OPTIONS,
        weather_options=WEATHER_OPTIONS,
        color_options=COLOR_OPTIONS,
        selected_preferences=selected_preferences,
        recommendations=recommendations,
        complete_outfit=complete_outfit,
    )


if __name__ == "__main__":
    app.run(debug=True)
