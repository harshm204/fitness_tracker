import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


class FitnessTracker:
    def __init__(self, file_name="fitness_activities.csv"):
        self.file_name = file_name
        try:
            self.df = pd.read_csv(self.file_name)
            # Fix: handle missing or incorrect column names
            expected_cols = ["Date", "Activity Type", "Duration (Minutes)", "Calories Burned"]

            # If columns don't match, reset dataframe
            if not all(col in self.df.columns for col in expected_cols):
                print("Warning: CSV format incorrect. Resetting dataset.")
                self.df = pd.DataFrame(columns=expected_cols)
            else:
                self.df['Date'] = pd.to_datetime(self.df['Date'], errors='coerce')
        except FileNotFoundError:
            self.df = pd.DataFrame(columns=["Date", "Activity Type", "Duration (Minutes)", "Calories Burned"])

    # 1. Log activity
    def log_activity(self, activity_type, duration, calories):
        if duration <= 0 or calories <= 0:
            print("Invalid input: Duration and calories must be positive.")
            return

        new_entry = {
            "Date": datetime.now().strftime("%Y-%m-%d"),
            "Activity Type": activity_type,
            "Duration (Minutes)": duration,
            "Calories Burned": calories
        }

        self.df = pd.concat([self.df, pd.DataFrame([new_entry])], ignore_index=True)
        print("Activity logged successfully!")

    # 2. Calculate metrics using NumPy
    def calculate_metrics(self):
        if self.df.empty:
            print("No data available.")
            return

        durations = self.df["Duration (Minutes)"].values
        calories = self.df["Calories Burned"].values

        total_calories = np.sum(calories)
        avg_duration = np.mean(durations)
        activity_count = len(self.df)

        print("\n--- Fitness Metrics ---")
        print(f"Total Calories Burned: {total_calories}")
        print(f"Average Duration: {avg_duration:.2f} minutes")
        print(f"Total Activities: {activity_count}")

    # 3. Filter activities
    def filter_activities(self, activity_type=None, start_date=None, end_date=None):
        filtered = self.df.copy()

        if activity_type:
            filtered = filtered[filtered["Activity Type"] == activity_type]

        if start_date:
            filtered = filtered[filtered["Date"] >= pd.to_datetime(start_date)]

        if end_date:
            filtered = filtered[filtered["Date"] <= pd.to_datetime(end_date)]

        return filtered

    # 4. Save data
    def save_data(self):
        self.df.to_csv(self.file_name, index=False)
        print("Data saved to CSV.")

    # 5. Visualization
    def visualize(self):
        if self.df.empty:
            print("No data to visualize.")
            return

        # Bar Chart: Time spent per activity
        activity_time = self.df.groupby("Activity Type")["Duration (Minutes)"].sum()
        activity_time.plot(kind='bar', title="Time Spent per Activity")
        plt.xlabel("Activity Type")
        plt.ylabel("Minutes")
        plt.show()

        # Line Chart: Calories over time
        self.df.sort_values("Date", inplace=True)
        plt.plot(self.df["Date"], self.df["Calories Burned"], marker='o')
        plt.title("Calories Burned Over Time")
        plt.xlabel("Date")
        plt.ylabel("Calories")
        plt.xticks(rotation=45)
        plt.show()

        # Pie Chart: Activity distribution
        activity_counts = self.df["Activity Type"].value_counts()
        activity_counts.plot(kind='pie', autopct='%1.1f%%', title="Activity Distribution")
        plt.ylabel("")
        plt.show()

        # Heatmap: Correlation
        corr = self.df[["Duration (Minutes)", "Calories Burned"]].corr()
        sns.heatmap(corr, annot=True)
        plt.title("Correlation Heatmap")
        plt.show()


# Sample dataset generator

def generate_sample_data(file_name="fitness_activities.csv"):
    data = {
        "Date": pd.date_range(start="2024-01-01", periods=10),
        "Activity Type": np.random.choice(["Running", "Cycling", "Yoga"], 10),
        "Duration (Minutes)": np.random.randint(20, 90, 10),
        "Calories Burned": np.random.randint(100, 500, 10)
    }

    df = pd.DataFrame(data)
    df.to_csv(file_name, index=False)
    print("Sample dataset created.")


# Menu-driven program

def main():
    tracker = FitnessTracker()

    while True:
        print("\n--- Personal Fitness Tracker ---")
        print("1. Log Activity")
        print("2. View Metrics")
        print("3. Filter Activities")
        print("4. Visualize Data")
        print("5. Save Data")
        print("6. Generate Sample Data")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            activity = input("Enter activity type: ")
            duration = float(input("Enter duration (minutes): "))
            calories = float(input("Enter calories burned: "))
            tracker.log_activity(activity, duration, calories)

        elif choice == '2':
            tracker.calculate_metrics()

        elif choice == '3':
            activity = input("Enter activity type (or press Enter to skip): ")
            start = input("Enter start date (YYYY-MM-DD) or press Enter: ")
            end = input("Enter end date (YYYY-MM-DD) or press Enter: ")

            filtered = tracker.filter_activities(
                activity_type=activity if activity else None,
                start_date=start if start else None,
                end_date=end if end else None
            )

            print(filtered)

        elif choice == '4':
            tracker.visualize()

        elif choice == '5':
            tracker.save_data()

        elif choice == '6':
            generate_sample_data()

        elif choice == '0':
            tracker.save_data()
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
