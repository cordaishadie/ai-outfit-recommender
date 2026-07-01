DROP TABLE IF EXISTS outfit_items;

CREATE TABLE outfit_items (
    item_id INTEGER PRIMARY KEY,
    item_name TEXT NOT NULL,
    item_type TEXT NOT NULL,
    color TEXT NOT NULL,
    style TEXT NOT NULL,
    occasion TEXT NOT NULL,
    season TEXT NOT NULL,
    weather TEXT NOT NULL,
    comfort_score INTEGER NOT NULL,
    versatility_score INTEGER NOT NULL,
    formality_score INTEGER NOT NULL,
    description TEXT
);

DROP TABLE IF EXISTS recommendation_results;

CREATE TABLE recommendation_results (
    item_id INTEGER,
    item_name TEXT,
    item_type TEXT,
    color TEXT,
    style TEXT,
    occasion TEXT,
    season TEXT,
    weather TEXT,
    comfort_score INTEGER,
    versatility_score INTEGER,
    formality_score INTEGER,
    description TEXT,
    recommendation_score REAL
);
