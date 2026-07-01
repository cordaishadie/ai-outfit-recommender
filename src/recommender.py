from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import OneHotEncoder, StandardScaler


DATA_PATH = Path("data/outfit_items.csv")
RECOMMENDATION_OUTPUT_PATH = Path("outputs/recommendation_results.csv")
COMPLETE_OUTFIT_OUTPUT_PATH = Path("outputs/complete_outfit.csv")
MODEL_PATH = Path("outputs/outfit_recommender_pipeline.joblib")

CATEGORICAL_FEATURES = ["item_type", "color", "style", "occasion", "season", "weather"]
NUMERIC_FEATURES = ["comfort_score", "versatility_score", "formality_score"]
OUTFIT_TYPES = ["top", "bottom", "shoes", "outerwear", "accessory"]


def load_items(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load outfit item data."""
    return pd.read_csv(path)


def build_preprocessor() -> ColumnTransformer:
    """Create preprocessing pipeline for categorical and numeric outfit features."""
    return ColumnTransformer(
        transformers=[
            ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
            ("numeric", StandardScaler(), NUMERIC_FEATURES),
        ]
    )


def build_user_profile(
    item_type: str,
    color: str,
    style: str,
    occasion: str,
    season: str,
    weather: str,
    comfort_score: int = 8,
    versatility_score: int = 8,
    formality_score: int = 6,
) -> pd.DataFrame:
    """Create a user preference profile for recommendation scoring."""
    return pd.DataFrame(
        [
            {
                "item_type": item_type,
                "color": color,
                "style": style,
                "occasion": occasion,
                "season": season,
                "weather": weather,
                "comfort_score": comfort_score,
                "versatility_score": versatility_score,
                "formality_score": formality_score,
            }
        ]
    )


def score_items_for_profile(
    df: pd.DataFrame,
    preprocessor: ColumnTransformer,
    preferred_style: str,
    occasion: str,
    season: str,
    weather: str,
    preferred_color: str,
    item_type: str,
) -> pd.DataFrame:
    """Score outfit items against a user profile using cosine similarity."""
    item_matrix = preprocessor.transform(df[CATEGORICAL_FEATURES + NUMERIC_FEATURES])

    profile = build_user_profile(
        item_type=item_type,
        color=preferred_color,
        style=preferred_style,
        occasion=occasion,
        season=season,
        weather=weather,
    )

    profile_matrix = preprocessor.transform(profile[CATEGORICAL_FEATURES + NUMERIC_FEATURES])
    scores = cosine_similarity(profile_matrix, item_matrix)[0]

    scored_items = df.copy()
    scored_items["recommendation_score"] = scores.round(4)

    return scored_items.sort_values(
        ["recommendation_score", "versatility_score", "comfort_score"],
        ascending=False,
    )


def recommend_items(
    preferred_style: str = "classy",
    occasion: str = "brunch",
    season: str = "spring",
    weather: str = "warm",
    preferred_color: str = "black",
    top_n: int = 15,
) -> pd.DataFrame:
    """Return ranked outfit item recommendations for a user preference profile."""
    df = load_items()
    preprocessor = build_preprocessor()
    preprocessor.fit(df[CATEGORICAL_FEATURES + NUMERIC_FEATURES])

    scored_frames = []

    for item_type in OUTFIT_TYPES:
        scored = score_items_for_profile(
            df=df,
            preprocessor=preprocessor,
            preferred_style=preferred_style,
            occasion=occasion,
            season=season,
            weather=weather,
            preferred_color=preferred_color,
            item_type=item_type,
        )

        scored = scored[scored["item_type"] == item_type].head(top_n)
        scored_frames.append(scored)

    recommendations = pd.concat(scored_frames).sort_values(
        ["recommendation_score", "versatility_score", "comfort_score"],
        ascending=False,
    )

    RECOMMENDATION_OUTPUT_PATH.parent.mkdir(exist_ok=True)
    recommendations.to_csv(RECOMMENDATION_OUTPUT_PATH, index=False)
    joblib.dump(preprocessor, MODEL_PATH)

    return recommendations


def build_complete_outfit(recommendations: pd.DataFrame) -> pd.DataFrame:
    """Build a complete outfit with one item from each major outfit category."""
    outfit_pieces = []

    for item_type in OUTFIT_TYPES:
        matches = recommendations[recommendations["item_type"] == item_type]
        if not matches.empty:
            outfit_pieces.append(matches.iloc[0])

    complete_outfit = pd.DataFrame(outfit_pieces)
    complete_outfit.to_csv(COMPLETE_OUTFIT_OUTPUT_PATH, index=False)

    return complete_outfit


if __name__ == "__main__":
    recs = recommend_items(
        preferred_style="soft glam",
        occasion="brunch",
        season="spring",
        weather="warm",
        preferred_color="cream",
        top_n=10,
    )

    outfit = build_complete_outfit(recs)

    print("Top outfit recommendations:")
    print(recs[["item_name", "item_type", "style", "occasion", "recommendation_score"]].head(10))

    print("\nComplete outfit suggestion:")
    print(outfit[["item_name", "item_type", "style", "recommendation_score"]])
