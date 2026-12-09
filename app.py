import sqlite3
# Connect to the ski_resort database
conn = sqlite3.connect("ski_resort.db")

def add_run(name, difficulty_id, mountain_id, length):
    """Add a new run"""
    cursor = conn.execute(
        "INSERT INTO Run (name, difficulty_id, mountain_id, length) VALUES (?,?,?,?)", 
        (name, difficulty_id, mountain_id, length)
    )
    return cursor.lastrowid

def view_runs():
    """View all runs in the database"""
    return conn.execute("SELECT * FROM Run").fetchall()

def search_runs(difficulty_id):
    """Search for runs filtered by difficulty level (1-4)"""
    return conn.execute("SELECT * FROM Run WHERE difficulty_id = ?", (difficulty_id,)).fetchall()

def update_run(run_id, length):
    """Update the length of a run"""
    cursor = conn.execute("UPDATE Run SET length = ? WHERE id = ?", (length, run_id))
    return cursor.rowcount > 0

def delete_run(run_id):
    """Delete a run"""
    cursor = conn.execute("DELETE FROM Run WHERE id = ?", (run_id,))
    return cursor.rowcount > 0

def view_connections():
    """View which runs are connected which"""
    return conn.execute("SELECT r1.name, r2.name FROM ConnectsTo c JOIN Run r1 ON c.primary_run_id = r1.id JOIN Run r2 ON c.secondary_run_id = r2.id").fetchall()

def main():
    while True:
        print("\nChoose an option:")
        print("1. Create ski run")
        print("2. List runs")
        print("3. Search runs")
        print("4. Update run")
        print("5. Delete run")
        print("6. View connections")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter run name: ")
            difficulty_id = int(input("Enter difficulty id (1-4): "))
            mountain_id = int(input("Enter mountain. id: "))
            length = int(input("Enter run length in metres: "))
            if add_run(name, difficulty_id, mountain_id, length):
                print("Run created successfully!")
        elif choice == "2":
            runs = view_runs()
            print("\nRuns in the database:")
            for run in runs:
                print(run)
        elif choice == "3":
            difficulty_id = int(input("Enter difficulty id (1-4): "))
            runs = search_runs(difficulty_id)
            for run in runs:
                print(run)
        elif choice == "4":
            run_id = int(input("Enter run ID: "))
            new_length = int(input("Enter new length: "))
            if update_run(run_id, new_length):
                print("Run updated successfully!")
            else:
                print("Run not found.")
        elif choice == "5":
            id = int(input("Enter id of run to delete: "))
            if delete_run(id):
                print("Run deleted successfully!")
            else:
                print("Run not found.")
        elif choice == "6":
            connections = view_connections()
            print("\nRun connections:")
            for connection in connections:
                print(connection[0], "connects to", connection[1])
        elif choice == "7":
            print("Exiting the application")
            break
        else:
            print("Invalid choice, please try again.")
    
    conn.close()
    print("Database connection closed.")

if __name__ == "__main__":
    main()