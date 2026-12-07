CREATE TABLE teams (
    id INTEGER PRIMARY KEY,
    name TEXT
);

CREATE TABLE players (
    name TEXT,
    id INTEGER PRIMARY KEY,
    price REAL,
    value REAL,
    starts_frac REAL,
    score REAL,
    points INTEGER,
    goals_scored INTEGER,
    assists INTEGER,
    minutes INTEGER,
    position TEXT,
    form REAL,
    starts INTEGER,
    team_id INTEGER REFERENCES teams(id)
);






    




