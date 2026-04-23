# Program Name: Assignment5.py
# Course: IT3883
# Student Name: Isaac Odeyemi
# Assignment Number: 5
# Due Date: Apr 22 2026
# Purpose: This program creates a SQLite database, creates a table to store
# temperature readings by day of the week, reads data from an input file,
# inserts the data into the table, and calculates the average temperature
# for Sunday and Thursday.
# List Specific resources used to complete the assignment:
# - Course notes
# - Python sqlite3 module documentation

import sqlite3

# Connect to the SQLite database (this will create the file if it does not exist)
connection = sqlite3.connect("Assignment5.db")
cursor = connection.cursor()

# Remove the table if it already exists so the program can be run more than once
cursor.execute("DROP TABLE IF EXISTS Temperature_Readings")

# Create the table with the required fields
cursor.execute("""
    CREATE TABLE Temperature_Readings (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Day_Of_Week TEXT,
        Temperature_Value REAL
    )
""")

# Open the input file and read each line
with open("Assignment5input.txt", "r") as input_file:
    for line in input_file:
        # Remove extra spaces and newline characters
        line = line.strip()

        # Skip blank lines if any exist
        if line != "":
            # Split the line into day and temperature
            parts = line.split()

            # Make sure the line has exactly two pieces of data
            if len(parts) == 2:
                day_of_week = parts[0]
                temperature_value = float(parts[1])

                # Insert the data into the database table
                cursor.execute("""
                    INSERT INTO Temperature_Readings (Day_Of_Week, Temperature_Value)
                    VALUES (?, ?)
                """, (day_of_week, temperature_value))

# Save the inserted records
connection.commit()

# Calculate the average temperature for Sunday
cursor.execute("""
    SELECT AVG(Temperature_Value)
    FROM Temperature_Readings
    WHERE Day_Of_Week = 'Sunday'
""")
sunday_average = cursor.fetchone()[0]

# Calculate the average temperature for Thursday
cursor.execute("""
    SELECT AVG(Temperature_Value)
    FROM Temperature_Readings
    WHERE Day_Of_Week = 'Thursday'
""")
thursday_average = cursor.fetchone()[0]

# Print the results to the console
print("Average temperature for Sunday:", round(sunday_average, 2))
print("Average temperature for Thursday:", round(thursday_average, 2))

# Close the database connection
connection.close()