# Student_Performance_Analysis

## Purpose

This project analyzes university student performance from attendance, study habits,
assignment marks, quiz marks, and final examination marks. It also prepares the data
for a future binary Pass/Fail prediction model.

## Tools and Libraries

- Python
- Pandas
- Matplotlib
- Scikit-learn

## Features

- Creates a DataFrame with 20 student records.
- Displays complete dataset details and basic Final_Marks statistics.
- Generates five required performance charts.
- Creates a binary Pass column.
- Separates features `X` and target `y`.
- Produces a 75/25 train/test split with `random_state=42`.
- Does not train or evaluate a machine learning model.

## Project Files

- `student_performance_analysis.py`: Complete analysis and ML data-preparation program.
- `student_data.csv`: Dataset used by the project.
- `screenshots/`: Generated graph images.
- `SUBMISSION_NOTES.md`: Brief explanations and interpretation evidence.

## Data Dictionary

- `Student_ID`: Unique student identifier.
- `Student_Name`: Student display name.
- `Attendance`: Attendance percentage.
- `Study_Hours`: Daily study hours.
- `Assignment_Marks`: Assignment score.
- `Quiz_Marks`: Quiz score.
- `Final_Marks`: Final examination score.
- `Pass`: Binary target, 1 for marks of 60 or above and 0 otherwise.

## Run Instructions

1. Install Python and the required libraries:
   ```bash
   pip install pandas matplotlib scikit-learn
   ```
2. Open a terminal in this project folder.
3. Run:
   ```bash
   python student_performance_analysis.py
   ```
4. Use the printed output as console evidence.
5. Use the PNG files in `screenshots/` as graph evidence.

## GitHub Submission

Initialize, commit, and push this repository using Git. Replace the placeholder URL
below after creating the GitHub repository:

`https://github.com/<username>/Student_Performance_Analysis`
