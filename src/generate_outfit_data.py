from pathlib import Path
import random

import pandas as pd


random.seed(42)

OUTPUT_PATH = Path("data/outfit_items.csv")

ITEM_LIBRARY = [
    {
        "item_type": "top",
        "base_name": "Tank Top",
        "styles": ["minimal", "streetwear", "athleisure", "trendy"],
        "occasions": ["brunch", "class", "errands", "travel", "gym"],
        "seasons": ["spring", "summer"],
        "weather": ["hot", "warm"],
    },
    {
        "item_type": "top",
        "base_name": "Silk Blouse",
        "styles": ["classy", "business casual", "soft glam"],
        "occasions": ["work", "brunch", "church", "date night"],
        "seasons": ["spring", "summer", "fall"],
        "weather": ["warm", "cool"],
    },
    {
        "item_type": "top",
        "base_name": "Graphic Tee",
        "styles": ["streetwear", "trendy", "athleisure"],
        "occasions": ["class", "errands", "travel"],
        "seasons": ["spring", "summer", "fall"],
        "weather": ["hot", "warm", "cool"],
    },
    {
        "item_type": "top",
        "base_name": "Knit Sweater",
        "styles": ["minimal", "classy", "business casual"],
        "occasions": ["work", "class", "church", "travel"],
        "seasons": ["fall", "winter"],
        "weather": ["cool", "cold"],
    },
    {
        "item_type": "bottom",
        "base_name": "Wide-Leg Jeans",
        "styles": ["minimal", "streetwear", "trendy"],
        "occasions": ["class", "brunch", "errands", "travel"],
        "seasons": ["spring", "fall", "winter"],
        "weather": ["warm", "cool", "cold"],
    },
    {
        "item_type": "bottom",
        "base_name": "Tailored Trousers",
        "styles": ["business casual", "classy", "minimal"],
        "occasions": ["work", "church", "brunch"],
        "seasons": ["spring", "fall", "winter"],
        "weather": ["warm", "cool", "cold"],
    },
    {
        "item_type": "bottom",
        "base_name": "Midi Skirt",
        "styles": ["classy", "soft glam", "business casual"],
        "occasions": ["work", "church", "brunch", "date night"],
        "seasons": ["spring", "summer", "fall"],
        "weather": ["hot", "warm", "cool"],
    },
    {
        "item_type": "bottom",
        "base_name": "Performance Leggings",
        "styles": ["athleisure", "minimal"],
        "occasions": ["gym", "errands", "travel"],
        "seasons": ["spring", "summer", "fall", "winter"],
        "weather": ["hot", "warm", "cool", "cold"],
    },
    {
        "item_type": "shoes",
        "base_name": "White Sneakers",
        "styles": ["minimal", "streetwear", "athleisure", "trendy"],
        "occasions": ["class", "errands", "travel", "gym"],
        "seasons": ["spring", "summer", "fall"],
        "weather": ["hot", "warm", "cool"],
    },
    {
        "item_type": "shoes",
        "base_name": "Block Heels",
        "styles": ["classy", "soft glam", "business casual"],
        "occasions": ["work", "church", "date night", "brunch"],
        "seasons": ["spring", "summer", "fall"],
        "weather": ["warm", "cool"],
    },
    {
        "item_type": "shoes",
        "base_name": "Ankle Boots",
        "styles": ["classy", "streetwear", "trendy"],
        "occasions": ["work", "date night", "brunch", "travel"],
        "seasons": ["fall", "winter"],
        "weather": ["cool", "cold", "rainy"],
    },
    {
        "item_type": "outerwear",
        "base_name": "Structured Blazer",
        "styles": ["business casual", "classy", "minimal"],
        "occasions": ["work", "church", "brunch"],
        "seasons": ["spring", "fall", "winter"],
        "weather": ["cool", "cold"],
    },
    {
        "item_type": "outerwear",
        "base_name": "Denim Jacket",
        "styles": ["streetwear", "trendy", "minimal"],
        "occasions": ["class", "errands", "brunch", "travel"],
        "seasons": ["spring", "fall"],
        "weather": ["warm", "cool"],
    },
    {
        "item_type": "accessory",
        "base_name": "Hoop Earrings",
        "styles": ["classy", "soft glam", "trendy", "minimal"],
        "occasions": ["brunch", "church", "date night", "work"],
        "seasons": ["spring", "summer", "fall", "winter"],
        "weather": ["hot", "warm", "cool", "cold"],
    },
    {
        "item_type": "accessory",
        "base_name": "Mini Shoulder Bag",
        "styles": ["classy", "soft glam", "trendy"],
        "occasions": ["brunch", "date night", "church", "work"],
        "seasons": ["spring", "summer", "fall"],
        "weather": ["hot", "warm", "cool"],
    },
]

COLORS = {
    "minimal": ["black", "white", "cream", "gray", "brown"],
    "streetwear": ["black", "denim", "green", "gray", "blue"],
    "soft glam": ["pink", "cream", "white", "gold", "brown"],
    "business casual": ["black", "white", "cream", "navy", "gray"],
    "athleisure": ["black", "gray", "green", "blue", "white"],
    "classy": ["black", "cream", "white", "brown", "gold"],
    "trendy": ["pink", "denim", "black", "green", "blue"],
}


def score_item(style: str, occasion: str, weather: str) -> tuple[int, int, int]:
    comfort = random.randint(5, 10)
    versatility = random.randint(5, 10)
    formality = random.randint(2, 9)

    if occasion in ["work", "church", "date night"]:
        formality = random.randint(6, 10)

    if occasion in ["gym", "errands", "travel"]:
        comfort = random.randint(8, 10)

    if style in ["minimal", "classy", "business casual"]:
        versatility = random.randint(7, 10)

    if weather in ["hot", "warm"]:
        comfort = max(comfort, 7)

    return comfort, versatility, formality


def generate_items(item_count: int = 180) -> pd.DataFrame:
    rows = []

    for item_id in range(1, item_count + 1):
        item = random.choice(ITEM_LIBRARY)
        style = random.choice(item["styles"])
        color = random.choice(COLORS[style])
        occasion = random.choice(item["occasions"])
        season = random.choice(item["seasons"])
        weather = random.choice(item["weather"])
        comfort_score, versatility_score, formality_score = score_item(style, occasion, weather)

        base_name = item["base_name"]
        if color == "denim" and "Denim" in base_name:
            item_name = base_name
        else:
            item_name = f"{color.title()} {base_name}"
        description = (
            f"{item_name} with a {style} style profile. "
            f"Recommended for {occasion}, especially during {season} in {weather} weather."
        )

        rows.append(
            {
                "item_id": item_id,
                "item_name": item_name,
                "item_type": item["item_type"],
                "color": color,
                "style": style,
                "occasion": occasion,
                "season": season,
                "weather": weather,
                "comfort_score": comfort_score,
                "versatility_score": versatility_score,
                "formality_score": formality_score,
                "description": description,
            }
        )

    return pd.DataFrame(rows)


if __name__ == "__main__":
    OUTPUT_PATH.parent.mkdir(exist_ok=True)
    df = generate_items()
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Generated {len(df)} outfit items.")
    print(f"Saved dataset to {OUTPUT_PATH}")
