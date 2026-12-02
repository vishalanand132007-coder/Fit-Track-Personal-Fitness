print("=======================")
print("Fit-Track-Personal-Fitness")
print("=======================")

NoOfDays = int(input("Enter the number of days you want to track: "))

Fitness_List = []

# Initialize total variables
Total_steps = 0
Total_calories = 0
Total_workout_duration = 0
Total_sleep_hours = 0

# Collect fitness details
for i in range(NoOfDays):

    print("\n========== DAY", i + 1, "==========")

    Date = input("Enter the date: ")
    Daily_activity = input("Enter the daily activity: ")
    Workout_name = input("Enter the workout name: ")
    Workout_duration = float(input("Enter the workout duration: "))
    Steps = int(input("Enter the total steps: "))
    Calories_burned = float(input("Enter the calories burned: "))
    Sleep_hours = float(input("Enter the sleep hours: "))

    fitness = [
        Date,
        Daily_activity,
        Workout_name,
        Workout_duration,
        Steps,
        Calories_burned,
        Sleep_hours
    ]

    Fitness_List.append(fitness)

    # Calculate totals
    Total_steps += Steps
    Total_calories += Calories_burned
    Total_workout_duration += Workout_duration
    Total_sleep_hours += Sleep_hours


# Display all fitness records
print("\n========== FITNESS RECORDS ==========")

for fitness in Fitness_List:

    print("\nDate:", fitness[0])
    print("Daily Activity:", fitness[1])
    print("Workout Name:", fitness[2])
    print("Workout Duration:", fitness[3], "minutes")
    print("Total Steps:", fitness[4])
    print("Calories Burned:", fitness[5])
    print("Sleep Hours:", fitness[6])
    print("-----------------------------")


# Display weekly summary
print("\n========== WEEKLY FITNESS SUMMARY ==========")

print("Total Steps:", Total_steps)
print("Total Calories Burned:", Total_calories)
print("Total Workout Duration:", Total_workout_duration, "minutes")
print("Total Sleep Hours:", Total_sleep_hours)

print("\nFitness tracking completed successfully!")