from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ITEM_DATA_PATH = Path("data/outfit_items.csv")
RECOMMENDATION_PATH = Path("outputs/recommendation_results.csv")
COMPLETE_OUTFIT_PATH = Path("outputs/complete_outfit.csv")

SCREENSHOTS_DIR = Path("screenshots")
OUTPUTS_DIR = Path("outputs")


def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    items = pd.read_csv(ITEM_DATA_PATH)
    recommendations = pd.read_csv(RECOMMENDATION_PATH)
    outfit = pd.read_csv(COMPLETE_OUTFIT_PATH)
    return items, recommendations, outfit


def save_item_type_chart(items: pd.DataFrame) -> None:
    counts = items["item_type"].value_counts()

    plt.figure(figsize=(8, 5))
    plt.bar(counts.index, counts.values)
    plt.title("Wardrobe Item Type Distribution")
    plt.xlabel("Item Type")
    plt.ylabel("Item Count")
    plt.tight_layout()
    plt.savefig(SCREENSHOTS_DIR / "item_type_distribution.png")
    plt.close()


def save_style_distribution_chart(items: pd.DataFrame) -> None:
    counts = items["style"].value_counts()

    plt.figure(figsize=(9, 5))
    plt.bar(counts.index, counts.values)
    plt.title("Style Distribution Across Outfit Items")
    plt.xlabel("Style")
    plt.ylabel("Item Count")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(SCREENSHOTS_DIR / "style_distribution.png")
    plt.close()


def save_recommendation_score_chart(recommendations: pd.DataFrame) -> None:
    top_recs = recommendations.sort_values("recommendation_score", ascending=False).head(10)

    plt.figure(figsize=(10, 6))
    plt.barh(top_recs["item_name"], top_recs["recommendation_score"])
    plt.title("Top Outfit Recommendation Scores")
    plt.xlabel("Recommendation Score")
    plt.ylabel("Item")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(SCREENSHOTS_DIR / "recommendation_scores.png")
    plt.close()


def save_complete_outfit_chart(outfit: pd.DataFrame) -> None:
    plt.figure(figsize=(10, 5))
    plt.bar(outfit["item_type"], outfit["recommendation_score"])
    plt.title("Complete Outfit Recommendation Scores")
    plt.xlabel("Outfit Piece")
    plt.ylabel("Recommendation Score")
    plt.tight_layout()
    plt.savefig(SCREENSHOTS_DIR / "complete_outfit_scores.png")
    plt.close()


def save_dashboard_preview(items: pd.DataFrame, recommendations: pd.DataFrame, outfit: pd.DataFrame) -> None:
    total_items = len(items)
    total_styles = items["style"].nunique()
    top_style = items["style"].value_counts().idxmax()
    average_score = round(recommendations["recommendation_score"].mean(), 3)
    outfit_count = len(outfit)

    fig = plt.figure(figsize=(12, 7))
    fig.suptitle("AI Outfit Recommender Dashboard Preview", fontsize=16)

    ax1 = fig.add_subplot(2, 2, 1)
    ax1.axis("off")
    kpi_text = (
        f"Total wardrobe items: {total_items}\n"
        f"Unique styles: {total_styles}\n"
        f"Most common style: {top_style}\n"
        f"Average recommendation score: {average_score}\n"
        f"Complete outfit pieces: {outfit_count}"
    )
    ax1.text(0.05, 0.75, kpi_text, fontsize=12, va="top")

    ax2 = fig.add_subplot(2, 2, 2)
    item_counts = items["item_type"].value_counts()
    ax2.bar(item_counts.index, item_counts.values)
    ax2.set_title("Item Type Mix")
    ax2.set_ylabel("Count")

    ax3 = fig.add_subplot(2, 2, 3)
    style_counts = items["style"].value_counts()
    ax3.bar(style_counts.index, style_counts.values)
    ax3.set_title("Style Mix")
    ax3.tick_params(axis="x", rotation=35)

    ax4 = fig.add_subplot(2, 2, 4)
    ax4.bar(outfit["item_type"], outfit["recommendation_score"])
    ax4.set_title("Complete Outfit Scores")
    ax4.set_ylabel("Score")

    plt.tight_layout()
    plt.savefig(SCREENSHOTS_DIR / "dashboard_preview.png")
    plt.close()


def save_project_summary(items: pd.DataFrame, recommendations: pd.DataFrame, outfit: pd.DataFrame) -> None:
    summary = {
        "total_items": [len(items)],
        "unique_styles": [items["style"].nunique()],
        "unique_occasions": [items["occasion"].nunique()],
        "average_recommendation_score": [round(recommendations["recommendation_score"].mean(), 4)],
        "complete_outfit_piece_count": [len(outfit)],
    }

    pd.DataFrame(summary).to_csv(OUTPUTS_DIR / "project_summary.csv", index=False)


def main() -> None:
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    OUTPUTS_DIR.mkdir(exist_ok=True)

    items, recommendations, outfit = load_data()

    save_item_type_chart(items)
    save_style_distribution_chart(items)
    save_recommendation_score_chart(recommendations)
    save_complete_outfit_chart(outfit)
    save_dashboard_preview(items, recommendations, outfit)
    save_project_summary(items, recommendations, outfit)

    print("Outfit insights generated successfully.")
    print(f"Saved charts to {SCREENSHOTS_DIR}")
    print(f"Saved project summary to {OUTPUTS_DIR / 'project_summary.csv'}")


if __name__ == "__main__":
    main()
