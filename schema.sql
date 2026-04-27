CREATE TABLE prompts (
    id SERIAL PRIMARY KEY,
    text TEXT
);

CREATE TABLE llm_responses (
    id SERIAL PRIMARY KEY,
    prompt_id INT,
    content TEXT,
    rating FLOAT
);

CREATE TABLE preference_pairs (
    id SERIAL PRIMARY KEY,
    prompt_id INT,
    winner_id INT,
    loser_id INT,
    confidence FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);