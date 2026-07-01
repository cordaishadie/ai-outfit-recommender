# AI Outfit Recommender

A machine learning and web app project that recommends outfit pieces based on a user's style preferences, occasion, season, weather, and preferred color.

## Project Overview

This project simulates how a fashion, retail, or personal styling platform could recommend outfit items using structured wardrobe data and machine learning similarity scoring.

The system generates a synthetic wardrobe dataset, scores items based on user preferences, creates a complete outfit suggestion, stores recommendation outputs, builds a SQLite database, generates dashboard visuals, and provides a Flask web interface for interactive recommendations.

## Why I Built This

I built this project because I am interested in the intersection of fashion, beauty, consumer behavior, and technology. Outfit recommendation systems are a practical example of how machine learning can personalize user experiences while also supporting product discovery and styling decisions.

This project shows how data science and software development can work together in a consumer-facing application.

## Tools Used

- Python
- Pandas
- NumPy
- scikit-learn
- Flask
- SQL
- SQLite
- Matplotlib
- Pytest
- Joblib
- HTML
- CSS

## Key Features

- Generates a synthetic wardrobe dataset with 180 outfit items
- Uses structured features such as style, occasion, season, weather, color, comfort, versatility, and formality
- Scores outfit items using cosine similarity
- Builds a complete outfit with a top, bottom, shoes, outerwear, and accessory
- Saves ranked recommendation outputs
- Creates a SQLite database for outfit and recommendation analysis
- Includes SQL queries for wardrobe and recommendation insights
- Generates dashboard-style charts and visual summaries
- Provides a Flask web app where users can select preferences and generate outfit recommendations
- Includes unit tests for the recommendation engine

## Visual Outputs

### Dashboard Preview

![Dashboard Preview](screenshots/dashboard_preview.png)

### Complete Outfit Scores

![Complete Outfit Scores](screenshots/complete_outfit_scores.png)

### Recommendation Scores

![Recommendation Scores](screenshots/recommendation_scores.png)

### Item Type Distribution

![Item Type Distribution](screenshots/item_type_distribution.png)

### Style Distribution

![Style Distribution](screenshots/style_distribution.png)

## Web App Preview

The Flask app allows users to select:

- Preferred style
- Occasion
- Season
- Weather
- Preferred color

The app then returns a ranked recommendation list and a complete outfit suggestion.

## Project Structure

```text
ai-outfit-recommender/
├── app/
│   ├── app.py
│   ├── static/
│   │   └── styles.css
│   └── templates/
│       └── index.html
├── data/
│   └── outfit_items.csv
├── outputs/
│   ├── complete_outfit.csv
│   ├── outfit_recommender.db
│   ├── outfit_recommender_pipeline.joblib
│   ├── project_summary.csv
│   └── recommendation_results.csv
├── screenshots/
│   ├── complete_outfit_scores.png
│   ├── dashboard_preview.png
│   ├── item_type_distribution.png
│   ├── recommendation_scores.png
│   └── style_distribution.png
├── sql/
│   ├── analysis_queries.sql
│   └── schema.sql
├── src/
│   ├── database.py
│   ├── generate_outfit_data.py
│   ├── outfit_insights.py
│   └── recommender.py
├── tests/
│   └── test_recommender.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Recommendation Approach

The recommender uses a feature-based similarity approach.

Categorical features:

- Item type
- Color
- Style
- Occasion
- Season
- Weather

Numeric features:

- Comfort score
- Versatility score
- Formality score

The project applies one-hot encoding to categorical variables, standard scaling to numeric variables, and cosine similarity to compare a user preference profile against available wardrobe items.

## Sample Business Questions

This project answers questions such as:

- Which outfit items best match a user's style preferences?
- Which item types are most represented in the wardrobe dataset?
- What styles appear most frequently?
- Which recommended items have the highest versatility?
- Can a full outfit be generated from ranked recommendations?
- How can fashion recommendation logic support a consumer-facing styling tool?

## How to Run This Project

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Generate the outfit dataset:

```bash
python src/generate_outfit_data.py
```

Run the recommender:

```bash
python src/recommender.py
```

Generate charts and dashboard visuals:

```bash
python src/outfit_insights.py
```

Create the SQLite database:

```bash
python src/database.py
```

Run the Flask app:

```bash
python app/app.py
```

Run tests:

```bash
python -m pytest
```

## SQL Analysis

The `sql/analysis_queries.sql` file includes queries for:

- Item count by outfit type
- Most common wardrobe styles
- Average recommendation score by item type
- Best recommendation for each outfit category
- High-versatility styling items

## Example Output

The recommender creates a complete outfit with:

- Top
- Bottom
- Shoes
- Outerwear
- Accessory

It also saves ranked recommendations to:

```text
outputs/recommendation_results.csv
```

And the final outfit suggestion to:

```text
outputs/complete_outfit.csv
```

## Future Improvements

- Add user login and saved style profiles
- Add real product images
- Add filtering by budget or brand
- Deploy the Flask app online
- Add a Streamlit dashboard
- Use collaborative filtering with user interaction data
- Connect recommendations to a retail product catalog

## Skills Demonstrated

- Machine learning recommendation logic
- Feature engineering
- Data generation
- Data analysis
- SQL database creation
- Flask web development
- Data visualization
- Python testing
- Consumer product thinking
- Portfolio-ready documentation