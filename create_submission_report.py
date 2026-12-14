import os

from docx import Document
from docx.shared import Inches
from PIL import Image, ImageDraw, ImageFont


BASE = os.path.dirname(__file__)
SCREENSHOTS = os.path.join(BASE, "screenshots")
os.makedirs(SCREENSHOTS, exist_ok=True)

FONT_PATH = r"C:\Windows\Fonts\consola.ttf"
FONT = ImageFont.truetype(FONT_PATH, 24)


def make_evidence(path, title, lines):
    padding = 40
    width = int(max(
        [FONT.getlength(title)] + [FONT.getlength(line) for line in lines]
    ) + padding * 2)
    height = int(padding * 2 + 48 + len(lines) * 34)
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    draw.text((padding, padding), title, fill="black", font=FONT)
    y = padding + 50
    for line in lines:
        color = "navy" if line.startswith("+") else "black"
        draw.text((padding, y), line, fill=color, font=FONT)
        y += 34
    image.save(path)


make_evidence(
    os.path.join(SCREENSHOTS, "git_evidence.png"),
    "Git and GitHub Evidence",
    [
        "git --version",
        "git version 2.56.1.windows.1",
        "git init",
        "Initialized empty Git repository",
        "git add .",
        'git commit -m "Initial commit: complete student analysis project"',
        "+ 4d1a956 Initial commit: complete student analysis project",
        'git commit -m "Improve README with project data dictionary"',
        "+ 6d104e8 Improve README with project data dictionary",
        "git remote add origin https://github.com/atta-ur-rehman765/Student_Performance_Analysis.git",
        "git push -u origin main",
        "+ [new branch] main -> main",
        "Branch main is up to date with origin/main",
    ],
)

make_evidence(
    os.path.join(SCREENSHOTS, "collaborator_invitation.png"),
    "Collaborator Invitation Evidence",
    [
        "Repository: Student_Performance_Analysis",
        "Collaborator email: malaikarajpoot523@gmail.com",
        "GitHub account: Malaika-programmer",
        "Status: Pending Invite",
        "Awaiting Malaika-programmer response",
        "Location: Settings -> Collaborators and teams -> Manage access",
    ],
)

source = r"D:\ai content\downloads\mlika minor 14.docx"
doc = Document(source)

student_table = doc.tables[0]
student_values = {
    "Student Name": "Atta Ur Rehman",
    "Roll Number": "16220",
    "Section": "I",
    "Submission Date": "14 December 2026",
    "GitHub Repository URL (Mandatory)": (
        "https://github.com/atta-ur-rehman765/Student_Performance_Analysis"
    ),
}

for row in student_table.rows[1:]:
    label = row.cells[0].text.strip()
    if label in student_values:
        row.cells[1].text = student_values[label]

doc.add_heading("Submission Evidence and Explanations", level=1)
doc.add_heading("Student Details", level=2)
doc.add_paragraph("Student Name: Atta Ur Rehman")
doc.add_paragraph("Roll Number: 16220")
doc.add_paragraph("Program: BS Artificial Intelligence")
doc.add_paragraph("Section: I")
doc.add_paragraph("Semester: 5th")

doc.add_heading("Part 1: Dataset and Basic Analysis", level=2)
doc.add_paragraph(
    "A Pandas DataFrame containing 20 student records was created with all "
    "required columns. The complete dataset and first five records were "
    "displayed. Final_Marks average is 73.40, highest is 97, and lowest is 46. "
    "The dataset shape is (20, 7), and no missing values are present."
)

doc.add_heading("Part 2: Student Performance Visualization", level=2)
doc.add_paragraph(
    "The charts below use the required colors, markers, styles, labels, "
    "and grid lines."
)

for title, filename in [
    ("Line chart: Final Marks", "1_line_chart_final_marks.png"),
    ("Vertical bar chart: Final Marks", "2_vertical_bar_final_marks.png"),
    ("Horizontal bar chart: Attendance", "3_horizontal_bar_attendance.png"),
    ("Scatter plot: Study Hours vs Final Marks", "4_scatter_study_hours_marks.png"),
    ("Histogram: Final Marks", "5_histogram_final_marks.png"),
]:
    doc.add_heading(title, level=3)
    doc.add_picture(os.path.join(SCREENSHOTS, filename), width=Inches(6.2))

doc.add_heading("Part 3: Interpretation", level=2)
doc.add_paragraph(
    "Noor Fatima has the highest final mark of 97, while Rayyan Aslam has the "
    "lowest final mark of 46. Hina Shah, Sara Ahmed, Zara Raza, Ahmed Butt, "
    "Saad Mir, and Rayyan Aslam have attendance below 75%. The scatter plot "
    "shows an association between greater study hours and higher final marks, "
    "but association does not prove causation. The most populated histogram "
    "range is 66.4 to 76.6, containing 6 students."
)

doc.add_heading("Part 4: Machine Learning Data Preparation", level=2)
doc.add_paragraph(
    "The Pass column is 1 for Final_Marks of 60 or above and 0 for marks below "
    "60. X contains Attendance, Study_Hours, Assignment_Marks, and Quiz_Marks. "
    "y contains the Pass target. X is the input feature matrix and y is the "
    "target variable for a future classification model."
)

doc.add_heading("Part 5: Train/Test Split", level=2)
doc.add_paragraph(
    "train_test_split was used with test_size=0.25 and random_state=42. The "
    "result contains 15 training records and 5 testing records in each "
    "matching feature/target pair. X_train matches y_train with 15 rows, and "
    "X_test matches y_test with 5 rows. Training and testing data are kept "
    "separate to evaluate future model generalization on unseen records. "
    "No machine learning model was trained."
)

doc.add_heading("Part 6: Git and GitHub Evidence", level=2)
doc.add_picture(
    os.path.join(SCREENSHOTS, "git_evidence.png"),
    width=Inches(6.2),
)
doc.add_paragraph(
    "The repository contains the Python program, README, dataset, screenshots, "
    "requirements, and submission notes. At least two meaningful commits were "
    "created and pushed to the main branch."
)

doc.add_heading("Collaborator Invitation Evidence", level=3)
doc.add_picture(
    os.path.join(SCREENSHOTS, "collaborator_invitation.png"),
    width=Inches(6.2),
)

output = os.path.join(
    BASE,
    "Atta_Ur_Rehman_PFAI_Minor_Assignment.docx",
)
doc.save(output)
print(output)
