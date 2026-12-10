from dataclasses import dataclass
from datetime import datetime


# Lambda functions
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


# Function to accept valid positive numbers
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


# Function to accept text
def get_text(message):

    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty.")


# Function to collect fitness details
def get_fitness_details():

    date = get_date()

    daily_activity = get_text("Enter Daily Activity: ")

    workout_name = get_text("Enter Workout Name: ")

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

    return Fitness(
        date,
        daily_activity,
        workout_name,
        workout_duration,
        steps,
        calories_burned,
        sleep_hours
    )


# Function to add fitness record
def add_fitness(records):

    print("\n--- ADD FITNESS DETAILS ---")

    fitness = get_fitness_details()

    # Check duplicate date
    for record in records:

        if record.date == fitness.date:
            print("Fitness record already exists for this date!")
            return

    records.append(fitness)

    print("\nFitness record added successfully!")


# Function to display one fitness record
def display_fitness(fitness):

    print("\nDate:", fitness.date)
    print("Daily Activity:", fitness.daily_activity)
    print("Workout Name:", fitness.workout_name)
    print("Workout Duration:", fitness.workout_duration, "minutes")
    print("Total Steps:", fitness.steps)
    print("Calories Burned:", fitness.calories_burned)
    print("Sleep Hours:", fitness.sleep_hours)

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

    date = input("\nEnter Date to Search (DD-MM-YYYY): ").strip()

    for fitness in records:

        if fitness.date == date:

            print("\nFitness Record Found!")
            display_fitness(fitness)
            return

    print("Fitness record not found.")


# Function to update fitness record
def update_fitness(records):

    date = input("\nEnter Date to Update (DD-MM-YYYY): ").strip()

    for fitness in records:

        if fitness.date == date:

            print("\nFitness Record Found!")
            print("Enter Updated Details:")

            new_fitness = get_fitness_details()

            # Check whether the new date already exists
            for record in records:

                if record != fitness and record.date == new_fitness.date:
                    print("Another record already exists for this date!")
                    return

            fitness.date = new_fitness.date
            fitness.daily_activity = new_fitness.daily_activity
            fitness.workout_name = new_fitness.workout_name
            fitness.workout_duration = new_fitness.workout_duration
            fitness.steps = new_fitness.steps
            fitness.calories_burned = new_fitness.calories_burned
            fitness.sleep_hours = new_fitness.sleep_hours

            print("\nFitness record updated successfully!")
            return

    print("Fitness record not found.")


# Function to delete fitness record
def delete_fitness(records):

    date = input("\nEnter Date to Delete (DD-MM-YYYY): ").strip()

    for fitness in records:

        if fitness.date == date:

            records.remove(fitness)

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

    total_calories = sum(fitness.calories_burned for fitness in records)

    total_workout_duration = sum(
        fitness.workout_duration for fitness in records
    )

    total_sleep_hours = sum(
        fitness.sleep_hours for fitness in records
    )

    # Calculate averages using lambda
    average_steps = calculate_average(total_steps, total_days)

    average_calories = calculate_average(total_calories, total_days)

    average_sleep = calculate_average(total_sleep_hours, total_days)

    # Find highest steps
    highest_steps = max(
        records,
        key=lambda fitness: fitness.steps
    )

    print("\n========== WEEKLY FITNESS SUMMARY ==========")

    print("Total Tracking Days:", total_days)
    print("Total Steps:", total_steps)
    print("Total Calories Burned:", total_calories)
    print("Total Workout Duration:", total_workout_duration, "minutes")
    print("Total Sleep Hours:", total_sleep_hours)

    print("\n--- DAILY AVERAGES ---")

    print("Average Steps:", round(average_steps, 2))
    print("Average Calories:", round(average_calories, 2))
    print("Average Sleep:", round(average_sleep, 2), "hours")

    print("\n--- BEST PERFORMANCE ---")

    print("Date:", highest_steps.date)
    print("Highest Steps:", highest_steps.steps)


# Function to display days with 10,000 or more steps
def good_fitness_days(records):

    result = [
        fitness
        for fitness in records
        if fitness.steps >= 10000
    ]

    print("\n--- GOOD FITNESS DAYS (10,000+ STEPS) ---")

    if result:

        for fitness in result:
            print(fitness.date, "-", fitness.steps, "steps")

    else:
        print("No days reached 10,000 steps.")


# Main function
def main():

    records = []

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
        print("8. Exit")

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
            print("\nThank you for using Fit-Track!")
            break

        else:
            print("Invalid choice! Please select 1 to 8.")


# Program execution
if __name__ == "__main__":
    main()