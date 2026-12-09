CREATE TABLE Mountain (
id INTEGER PRIMARY KEY,
country TEXT NOT NULL,
altitude INTEGER NOT NULL
);
CREATE TABLE Difficulty (
id INTEGER PRIMARY KEY,
colour TEXT NOT NULL,
level TEXT NOT NULL
);
CREATE TABLE Run (
id INTEGER PRIMARY KEY,
name TEXT NOT NULL,
difficulty_id INTEGER NOT NULL,
mountain_id INTEGER NOT NULL,
length INTEGER NOT NULL,
FOREIGN KEY (difficulty_id) REFERENCES Difficulty(id),
FOREIGN KEY (mountain_id) REFERENCES Mountain(id)
);
CREATE TABLE ConnectsTo (
id INTEGER PRIMARY KEY,
primary_run_id INTEGER NOT NULL,
secondary_run_id INTEGER NOT NULL,
FOREIGN KEY (primary_run_id) REFERENCES Run(id),
FOREIGN KEY (secondary_run_id) REFERENCES Run(id),
UNIQUE (primary_run_id, secondary_run_id)
);
-- Values generated with ChatGPT
INSERT INTO Mountain (id, country, altitude)
VALUES
(1, 'Canada', 2285),
(2, 'United States', 4401),
(3, 'Switzerland', 3454),
(4, 'France', 3842),
(5, 'Austria', 3798);
INSERT INTO Difficulty (id, colour, level)
VALUES
(1, 'Green', 'Easy'),
(2, 'Blue', 'Intermediate'),
(3, 'Black', 'Hard'),
(4, 'Double Black', 'Expert');
INSERT INTO Run (id, name, difficulty_id, mountain_id, length)
VALUES
(1, 'Eagle Trail', 1, 1, 1200),
(2, 'Bear Creek', 2, 1, 2400),
(3, 'Black Diamond', 3, 1, 1800),
(4, 'Summit Ridge', 4, 2, 3200),
(5, 'Pine Valley', 1, 2, 1500),
(6, 'Glacier Run', 3, 3, 2800),
(7, 'Alpine Express', 2, 4, 3500),
(8, 'Steep Peak', 4, 5, 2100),
(9, 'Forest Trail', 1, 3, 900),
(10, 'Mountain Pass', 2, 5, 2600);
INSERT INTO ConnectsTo (id, primary_run_id, secondary_run_id)
VALUES
(1, 1, 2),
(2, 2, 3),
(3, 3, 4),
(4, 5, 6),
(5, 6, 7),
(6, 7, 8),
(7, 9, 10),
(8, 1, 5);