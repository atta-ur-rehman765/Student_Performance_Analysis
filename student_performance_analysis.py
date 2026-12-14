import os

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split


# Create a DataFrame containing at least 15 university student records.
student_data = {
    "Student_ID": [f"S{i:03d}" for i in range(1, 21)],
    "Student_Name": [
        "Ali Khan", "Hina Shah", "Usman Malik", "Sara Ahmed", "Bilal Iqbal",
        "Ayesha Noor", "Hamza Tariq", "Zara Raza", "Fahad Ali", "Maham Saleem",
        "Ahmed Butt", "Laiba Hassan", "Danish Javed", "Noor Fatima", "Saad Mir",
        "Iqra Zahid", "Rayyan Aslam", "Maryam Khan", "Omar Farooq", "Eman Qureshi",
    ],
    "Attendance": [92, 68, 85, 74, 95, 78, 88, 65, 82, 91,
                   70, 89, 76, 97, 73, 84, 62, 93, 79, 86],
    "Study_Hours": [5.5, 3.0, 4.5, 3.5, 6.0, 4.0, 5.0, 2.5, 4.5, 5.5,
                    3.0, 5.0, 4.0, 6.5, 3.5, 4.5, 2.0, 6.0, 4.0, 5.0],
    "Assignment_Marks": [88, 52, 75, 58, 92, 65, 84, 48, 72, 90,
                         55, 79, 68, 94, 61, 76, 45, 89, 70, 81],
    "Quiz_Marks": [85, 55, 78, 62, 94, 68, 80, 50, 74, 89,
                   58, 82, 70, 96, 64, 73, 48, 91, 67, 79],
    "Final_Marks": [86, 54, 76, 60, 95, 67, 82, 49, 73, 91,
                    57, 80, 69, 97, 63, 75, 46, 93, 71, 84],
}

df = pd.DataFrame(student_data)


def create_output_folder():
    output_folder = os.path.join(os.path.dirname(__file__), "screenshots")
    os.makedirs(output_folder, exist_ok=True)
    return output_folder


def print_dataset_analysis():
    print("Complete Dataset:")
    print(df.to_string(index=False))
    print("\nFirst Five Records:")
    print(df.head().to_string(index=False))

    print("\nFinal Marks Summary:")
    print(f"Average: {df['Final_Marks'].mean():.2f}")
    print(f"Highest: {df['Final_Marks'].max()}")
    print(f"Lowest: {df['Final_Marks'].min()}")

    print("\nDataset Shape:")
    print(df.shape)
    print("\nColumn Names:")
    print(df.columns.tolist())
    print("\nData Types:")
    print(df.dtypes.to_string())
    print("\nMissing-Value Counts:")
    print(df.isnull().sum().to_string())


def create_visualizations(output_folder):
    plt.figure(figsize=(10, 6))
    plt.plot(
        df["Student_Name"],
        df["Final_Marks"],
        color="green",
        marker="o",
        linestyle="--",
        label="Final Marks",
    )
    plt.title("Final Marks by Student")
    plt.xlabel("Student Name")
    plt.ylabel("Final Marks")
    plt.xticks(rotation=45, ha="right")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "1_line_chart_final_marks.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(10, 6))
    bars = plt.bar(
        df["Student_Name"],
        df["Final_Marks"],
        color="skyblue",
        width=0.6,
    )
    plt.bar_label(bars, padding=3)
    plt.title("Comparison of Final Marks")
    plt.xlabel("Student Name")
    plt.ylabel("Final Marks")
    plt.xticks(rotation=45, ha="right")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "2_vertical_bar_final_marks.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(10, 7))
    plt.barh(
        df["Student_Name"],
        df["Attendance"],
        color="orange",
    )
    plt.title("Attendance Percentage by Student")
    plt.xlabel("Attendance Percentage")
    plt.ylabel("Student Name")
    plt.grid(axis="x")
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "3_horizontal_bar_attendance.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(8, 6))
    plt.scatter(
        df["Study_Hours"],
        df["Final_Marks"],
        color="red",
        marker="o",
        s=100,
    )
    plt.title("Study Hours versus Final Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Final Marks")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "4_scatter_study_hours_marks.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(8, 6))
    plt.hist(
        df["Final_Marks"],
        bins=5,
        color="purple",
        edgecolor="black",
    )
    plt.title("Distribution of Final Marks")
    plt.xlabel("Final Marks")
    plt.ylabel("Number of Students")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "5_histogram_final_marks.png"), dpi=150)
    plt.close()


def print_interpretations():
    highest_mark = df["Final_Marks"].max()
    lowest_mark = df["Final_Marks"].min()
    highest_students = df.loc[df["Final_Marks"] == highest_mark, "Student_Name"].tolist()
    lowest_students = df.loc[df["Final_Marks"] == lowest_mark, "Student_Name"].tolist()
    low_attendance = df.loc[df["Attendance"] < 75, ["Student_Name", "Attendance"]]

    print("\nHighest Final-Marks Students:")
    print(", ".join(highest_students), "(", highest_mark, ")")
    print("\nLowest Final-Marks Students:")
    print(", ".join(lowest_students), "(", lowest_mark, ")")
    print("\nStudents with Attendance Below 75%:")
    print(low_attendance.to_string(index=False))

    # Recalculate the exact five intervals using NumPy-compatible range edges.
    hist_counts, bin_edges = __import__("numpy").histogram(df["Final_Marks"], bins=5)
    peak_index = int(hist_counts.argmax())
    print(
        "\nMost-Populated Marks Range:",
        f"{bin_edges[peak_index]:.1f}-{bin_edges[peak_index + 1]:.1f}",
        f"with {hist_counts[peak_index]} students",
    )

    print("\nObservations:")
    print("1. The highest final mark is 97 and the lowest is 46.")
    print("2. The scatter plot suggests that students with more study hours generally earn higher marks.")
    print("   This is an observed association, not proof of causation.")
    print("3. Several students have attendance below 75%, which is worth further attention.")
    print("4. Most final marks fall in the range identified above.")


def prepare_ml_data():
    df["Pass"] = df["Final_Marks"].apply(lambda marks: 1 if marks >= 60 else 0)

    feature_columns = [
        "Attendance",
        "Study_Hours",
        "Assignment_Marks",
        "Quiz_Marks",
    ]
    X = df[feature_columns]
    y = df["Pass"]

    print("\nFeature Matrix X:")
    print(X.to_string(index=False))
    print("\nTarget Variable y:")
    print(y.to_string(index=False))

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
    )

    print("\nTraining and Testing Record Counts:")
    print(f"X_train: {len(X_train)}")
    print(f"X_test: {len(X_test)}")
    print(f"y_train: {len(y_train)}")
    print(f"y_test: {len(y_test)}")

    print("\nMatching-Row Verification:")
    print(f"X_train rows == y_train rows: {len(X_train) == len(y_train)}")
    print(f"X_test rows == y_test rows: {len(X_test) == len(y_test)}")

    print("\nX and y Purpose:")
    print("X contains the four input features used to predict student outcomes.")
    print("y contains the binary Pass/Fail target; 1 means Pass and 0 means Fail.")
    print("\nTraining and Testing Purpose:")
    print("Training data teaches the future model patterns. Testing data evaluates it on")
    print("unseen records, so separation helps estimate generalization performance.")
    print("\nNo machine learning model was trained; this program only prepares the data.")


def main():
    output_folder = create_output_folder()
    print_dataset_analysis()
    create_visualizations(output_folder)
    print_interpretations()
    prepare_ml_data()
    df.to_csv(
        os.path.join(os.path.dirname(__file__), "student_data.csv"),
        index=False,
    )
    print("\nGraphs saved in:", output_folder)


if __name__ == "__main__":
    main()
