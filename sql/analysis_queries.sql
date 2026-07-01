-- Count outfit items by type
SELECT
    item_type,
    COUNT(*) AS item_count
FROM outfit_items
GROUP BY item_type
ORDER BY item_count DESC;

-- Most common styles in the wardrobe dataset
SELECT
    style,
    COUNT(*) AS style_count
FROM outfit_items
GROUP BY style
ORDER BY style_count DESC;

-- Average recommendation score by item type
SELECT
    item_type,
    ROUND(AVG(recommendation_score), 3) AS avg_recommendation_score
FROM recommendation_results
GROUP BY item_type
ORDER BY avg_recommendation_score DESC;

-- Best recommendation for each outfit category
SELECT
    item_type,
    item_name,
    style,
    occasion,
    recommendation_score
FROM recommendation_results
WHERE recommendation_score IN (
    SELECT MAX(recommendation_score)
    FROM recommendation_results AS inner_results
    WHERE inner_results.item_type = recommendation_results.item_type
)
ORDER BY recommendation_score DESC;

-- High-versatility items for styling flexibility
SELECT
    item_name,
    item_type,
    style,
    occasion,
    versatility_score,
    recommendation_score
FROM recommendation_results
WHERE versatility_score >= 8
ORDER BY recommendation_score DESC, versatility_score DESC;
