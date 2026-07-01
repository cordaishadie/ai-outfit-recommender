import pandas as pd

from src.recommender import (
    OUTFIT_TYPES,
    build_complete_outfit,
    recommend_items,
)


def test_recommend_items_returns_results():
    recommendations = recommend_items(
        preferred_style="soft glam",
        occasion="brunch",
        season="spring",
        weather="warm",
        preferred_color="cream",
        top_n=5,
    )

    assert not recommendations.empty
    assert "recommendation_score" in recommendations.columns
    assert recommendations["recommendation_score"].between(-1, 1).all()


def test_complete_outfit_has_expected_categories():
    recommendations = recommend_items(
        preferred_style="soft glam",
        occasion="brunch",
        season="spring",
        weather="warm",
        preferred_color="cream",
        top_n=10,
    )

    outfit = build_complete_outfit(recommendations)

    assert len(outfit) == 5
    assert set(outfit["item_type"]) == set(OUTFIT_TYPES)


def test_recommendations_include_required_columns():
    recommendations = recommend_items(
        preferred_style="classy",
        occasion="work",
        season="fall",
        weather="cool",
        preferred_color="black",
        top_n=5,
    )

    required_columns = {
        "item_id",
        "item_name",
        "item_type",
        "color",
        "style",
        "occasion",
        "season",
        "weather",
        "comfort_score",
        "versatility_score",
        "formality_score",
        "recommendation_score",
    }

    assert required_columns.issubset(set(recommendations.columns))
