from pathlib import Path
import sqlite3

import pandas as pd


ITEM_DATA_PATH = Path("data/outfit_items.csv")
RECOMMENDATION_PATH = Path("outputs/recommendation_results.csv")
DATABASE_PATH = Path("outputs/outfit_recommender.db")


def load_csvs() -> tuple[pd.DataFrame, pd.DataFrame]:
    items = pd.read_csv(ITEM_DATA_PATH)
    recommendations = pd.read_csv(RECOMMENDATION_PATH)
    return items, recommendations


def create_database() -> None:
    DATABASE_PATH.parent.mkdir(exist_ok=True)

    items, recommendations = load_csvs()

    with sqlite3.connect(DATABASE_PATH) as conn:
        items.to_sql("outfit_items", conn, if_exists="replace", index=False)
        recommendations.to_sql("recommendation_results", conn, if_exists="replace", index=False)

        item_count = conn.execute("SELECT COUNT(*) FROM outfit_items").fetchone()[0]
        recommendation_count = conn.execute("SELECT COUNT(*) FROM recommendation_results").fetchone()[0]

    print(f"Created database at {DATABASE_PATH}")
    print(f"Loaded {item_count} outfit items.")
    print(f"Loaded {recommendation_count} recommendation rows.")


if __name__ == "__main__":
    create_database()
