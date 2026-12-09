1. Chosen dataset
- My project involves a ski resort based dataset that stores information about different mountains, the runs on each mountain, information on the different runs, and connections between runs. Users are able to manage and edit the ski resort data.

2. Relationships between tables
- Mountain table stores information about each mountain, including country and altitude.
- Run table stores information about each run, including difficulty level, which mountain it's on,   and the length of the run. It is connected to Mountain and Difficulty tables through foreign keys (mountain_id and difficulty_id).
- Difficulty table stores the difficulty levels of ski runs.
- ConnectsTo table stores information about connections between runs. It allows for two ski runs to be connected by referencing the Run table through two foreign keys (primary_run_id, secondary_run_id).

3. How to run the application
- In the terminal, you can run the program by using command "python app.py". The menu will ask you to select from different options that allow for you to create, read, update, or delete ski run records. Exiting the program is also an option.