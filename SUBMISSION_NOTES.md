# Submission Notes

## Student Information

- Student Name: ____________________________________________
- Roll Number: ____________________________________________
- Section: ____________________________________________
- Submission Date: ____________________________________________
- GitHub Repository URL: https://github.com/atta-ur-rehman765/Student_Performance_Analysis

## Part 1: Dataset and Basic Analysis

The project uses a Pandas DataFrame with 20 records and all required columns. It
displays the complete dataset, the first five records, Final_Marks statistics,
shape, column names, data types, and missing-value counts.

## Part 2: Graphs

The program creates:

1. A green dashed line chart with circular markers.
2. A vertical sky-blue bar chart with values above the bars.
3. A horizontal orange attendance chart with X-axis grid lines.
4. A red scatter plot of Study_Hours versus Final_Marks.
5. A purple histogram with five bins and black edges.

## Part 3: Observations

- Noor Fatima has the highest final mark: 97.
- Hina Shah, Sara Ahmed, Zara Raza, Ahmed Butt, Saad Mir, and Rayyan Aslam have
  attendance below 75 percent, and these records should be reviewed carefully.
- The scatter plot indicates an association between greater study hours and higher
  final marks. Association does not prove causation.
- The histogram identifies the marks range with the largest student count.

## Parts 4 and 5

`Pass` is 1 for Final_Marks at or above 60 and 0 otherwise. `X` contains Attendance,
Study_Hours, Assignment_Marks, and Quiz_Marks. `y` contains Pass.

The `train_test_split(test_size=0.25, random_state=42)` call creates 15 training
records and 5 testing records from the 20-record dataset. Training and testing rows
remain separate to avoid evaluating a future model on data used to train it.
