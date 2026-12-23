from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd


# File names
JSON_FILE = "fitness.json"
CSV_FILE = "fitness.csv"


# Lambda function
calculate_average = lambda total, count: total / count


# Dataclass
@dataclass
class Fitness:
    date: str
    daily_activity: str
    workout_name: str
    workout_duration: float
    steps: int
    calories_burned: float
    sleep_hours: float
    status: str


# Function to accept valid numbers
def get_number(message, number_type=float):

    while True:
        try:
            value = number_type(input(message))

            if value < 0:
                print("Value cannot be negative.")
            else:
                return value

        except ValueError:
            print("Invalid input! Enter a valid number.")


# Function to validate date
def get_date():

    while True:
        date = input("Enter Date (DD-MM-YYYY): ")

        try:
            datetime.strptime(date, "%d-%m-%Y")
            return date

        except ValueError:
            print("Invalid date format!")


# Function to calculate fitness status
def get_status(steps):

    if steps >= 10000:
        return "Good Fitness"

    elif steps >= 5000:
        return "Moderate Fitness"

    else:
        return "Increase Physical Activity"


# Function to save fitness records in JSON
def save_json(records):

    try:
        fitness_data = [asdict(fitness) for fitness in records]

        with open(JSON_FILE, "w") as file:
            json.dump(fitness_data, file, indent=4)

        print("Fitness records saved in JSON successfully!")

    except OSError as error:
        print("Error saving JSON file:", error)


# Function to load fitness records from JSON
def load_json():

    try:
        with open(JSON_FILE, "r") as file:
            fitness_data = json.load(file)

        records = []

        for record in fitness_data:
            fitness = Fitness(**record)
            records.append(fitness)

        print("Fitness records loaded successfully!")

        return records

    except FileNotFoundError:
        print("No existing JSON file found. Starting new records.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []


# Function to add fitness record
def add_fitness(records):

    print("\n--- ADD FITNESS DETAILS ---")

    date = get_date()

    # Check duplicate date
    for fitness in records:

        if fitness.date == date:
            print("Fitness record already exists for this date!")
            return

    daily_activity = input("Enter Daily Activity: ").strip()

    workout_name = input("Enter Workout Name: ").strip()

    workout_duration = get_number(
        "Enter Workout Duration (minutes): "
    )

    steps = get_number(
        "Enter Total Steps: ", int
    )

    calories_burned = get_number(
        "Enter Calories Burned: "
    )

    sleep_hours = get_number(
        "Enter Sleep Hours: "
    )

    status = get_status(steps)

    fitness = Fitness(
        date,
        daily_activity,
        workout_name,
        workout_duration,
        steps,
        calories_burned,
        sleep_hours,
        status
    )

    records.append(fitness)

    save_json(records)

    print("\nFitness record added successfully!")


# Function to display one fitness record
def display_fitness(fitness):

    print("\nDate:", fitness.date)
    print("Daily Activity:", fitness.daily_activity)
    print("Workout Name:", fitness.workout_name)
    print("Workout Duration:", fitness.workout_duration)
    print("Total Steps:", fitness.steps)
    print("Calories Burned:", fitness.calories_burned)
    print("Sleep Hours:", fitness.sleep_hours)
    print("Fitness Status:", fitness.status)

    print("-" * 50)


# Function to view all fitness records
def view_fitness(records):

    print("\n--- ALL FITNESS RECORDS ---")

    if not records:
        print("No fitness records available.")
        return

    for fitness in records:
        display_fitness(fitness)


# Function to search fitness record
def search_fitness(records):

    date = input("\nEnter Date to Search: ").strip()

    for fitness in records:

        if fitness.date == date:
            print("\nFitness Record Found!")
            display_fitness(fitness)
            return

    print("Fitness record not found.")


# Function to update fitness record
def update_fitness(records):

    date = input("\nEnter Date to Update: ").strip()

    for fitness in records:

        if fitness.date == date:

            print("\nFitness Record Found!")
            print("Enter Updated Details:")

            new_date = get_date()

            # Check duplicate date
            for record in records:

                if record != fitness and record.date == new_date:
                    print("Another record already exists for this date!")
                    return

            fitness.daily_activity = input("Enter Daily Activity: ").strip()

            fitness.workout_name = input("Enter Workout Name: ").strip()

            fitness.workout_duration = get_number(
                "Enter Workout Duration (minutes): "
            )

            fitness.steps = get_number(
                "Enter Total Steps: ", int
            )

            fitness.calories_burned = get_number(
                "Enter Calories Burned: "
            )

            fitness.sleep_hours = get_number(
                "Enter Sleep Hours: "
            )

            fitness.date = new_date

            fitness.status = get_status(fitness.steps)

            save_json(records)

            print("\nFitness record updated successfully!")
            return

    print("Fitness record not found.")


# Function to delete fitness record
def delete_fitness(records):

    date = input("\nEnter Date to Delete: ").strip()

    for fitness in records:

        if fitness.date == date:

            records.remove(fitness)

            save_json(records)

            print("Fitness record deleted successfully!")
            return

    print("Fitness record not found.")


# Function to display weekly summary
def weekly_summary(records):

    if not records:
        print("No fitness records available.")
        return

    total_days = len(records)

    total_steps = sum(fitness.steps for fitness in records)

    total_calories = sum(
        fitness.calories_burned for fitness in records
    )

    total_workout = sum(
        fitness.workout_duration for fitness in records
    )

    total_sleep = sum(
        fitness.sleep_hours for fitness in records
    )

    average_steps = calculate_average(total_steps, total_days)

    average_calories = calculate_average(total_calories, total_days)

    average_sleep = calculate_average(total_sleep, total_days)

    highest_fitness = max(
        records,
        key=lambda fitness: fitness.steps
    )

    print("\n--- WEEKLY FITNESS SUMMARY ---")

    print("Total Tracking Days:", total_days)
    print("Total Steps:", total_steps)
    print("Total Calories Burned:", total_calories)
    print("Total Workout Duration:", total_workout)
    print("Total Sleep Hours:", total_sleep)

    print("\n--- DAILY AVERAGES ---")

    print("Average Steps:", round(average_steps, 2))
    print("Average Calories:", round(average_calories, 2))
    print("Average Sleep:", round(average_sleep, 2))

    print("\n--- BEST PERFORMANCE ---")

    print("Date:", highest_fitness.date)
    print("Highest Steps:", highest_fitness.steps)


# Function to display good fitness days
def good_fitness_days(records):

    result = [
        fitness.date
        for fitness in records
        if fitness.status == "Good Fitness"
    ]

    print("\n--- GOOD FITNESS DAYS ---")

    if result:

        for date in result:
            print(date)

    else:
        print("No good fitness days found.")


# Function to export fitness records to CSV
def export_csv(records):

    if not records:
        print("No fitness records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Date",
                "Daily_Activity",
                "Workout_Name",
                "Workout_Duration",
                "Steps",
                "Calories_Burned",
                "Sleep_Hours",
                "Status"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for fitness in records:

                record = {
                    "Date": fitness.date,
                    "Daily_Activity": fitness.daily_activity,
                    "Workout_Name": fitness.workout_name,
                    "Workout_Duration": fitness.workout_duration,
                    "Steps": fitness.steps,
                    "Calories_Burned": fitness.calories_burned,
                    "Sleep_Hours": fitness.sleep_hours,
                    "Status": fitness.status
                }

                writer.writerow(record)

        print("Fitness dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV file:", error)


# Function to read and display CSV using Pandas
def view_csv_dataset():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- FITNESS DATASET FROM CSV ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV file:", error)


# Function to read and display JSON using Pandas
def view_json_dataset():

    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- FITNESS DATASET FROM JSON ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON file:", error)


# Main function
def main():

    # Load previous fitness records
    records = load_json()

    while True:

        print("\n" + "=" * 55)
        print("              FIT-TRACK DASHBOARD")
        print("           Personal Fitness Tracker")
        print("=" * 55)

        print("1. Add Daily Fitness Details")
        print("2. View All Fitness Records")
        print("3. Search Fitness Record by Date")
        print("4. Update Fitness Record")
        print("5. Delete Fitness Record")
        print("6. Display Weekly Fitness Summary")
        print("7. Display Good Fitness Days")
        print("8. Export Fitness Dataset to CSV")
        print("9. View CSV Dataset using Pandas")
        print("10. View JSON Dataset using Pandas")
        print("11. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_fitness(records)

        elif choice == "2":
            view_fitness(records)

        elif choice == "3":
            search_fitness(records)

        elif choice == "4":
            update_fitness(records)

        elif choice == "5":
            delete_fitness(records)

        elif choice == "6":
            weekly_summary(records)

        elif choice == "7":
            good_fitness_days(records)

        elif choice == "8":
            export_csv(records)

        elif choice == "9":
            view_csv_dataset()

        elif choice == "10":
            view_json_dataset()

        elif choice == "11":
            print("\nThank you for using Fit-Track!")
            break

        else:
            print("Invalid choice! Please select 1 to 11.")


# Program execution
if __name__ == "__main__":
    main()