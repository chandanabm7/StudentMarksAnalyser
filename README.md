# 📊 Student Marks Analyser

A Python-based terminal application to manage, analyse, and generate reports for student academic performance.

## 📌 Features

- **Student Management**
  - Add students with optional roll numbers
  - Remove students
  - Persistent data storage using JSON
- **Marks Entry**
  - Enter/update marks per subject (0–100)
  - Supports multiple configurable subjects
- **Individual Report Card**
  - Grade per subject (A+ to F)
  - Visual bar chart per subject
  - Best and worst subject identification
  - Overall percentage and grade
- **Class Analysis**
  - Subject-wise average, max, min, and pass rate
  - Grade distribution across the class
  - Top 3 and bottom performers highlighted
- **Rank List**
  - Full class ranking with medals 🥇🥈🥉
  - Sorted by percentage
- **Settings**
  - Configure class name
  - Add/remove subjects dynamically
  - Clear all data

## 🧠 Concepts Used

- File I/O with `json` module for persistent storage
- `statistics` module for mean, etc.
- Object-like data modelling using Python dictionaries
- Modular function design
- ANSI escape codes for terminal color formatting
- Sorting with `sorted()` and lambda key functions
- Input validation and error handling

## 🚀 How to Run

### Prerequisites

- Python 3.6 or above (no external libraries required)

### Run

```bash
python student_marks_analyser.py
```

> A `student_data.json` file is created automatically to save all data.

## 📂 Project Structure

```
StudentMarksAnalyser/
├── student_marks_analyser.py              # Main source file
├── README.md                              # This file
├── VIVA_NOTES.md                          # Viva preparation notes
├── StudentMarksAnalyser_Report.pdf        # Project report (PDF)
├── StudentMarksAnalyser_Report.docx       # Project report (Word)
├── StudentMarksAnalyser_Viva_Questions.pdf # Viva Q&A
├── StudentMarksAnalyser_Presentation.pptx # Presentation slides
├── StudentMarksAnalyser_Presentation.pdf  # Same slides as PDF
└── screenshots/                           # App screenshots (PNG)
```

## Screenshots

| Main menu | Report card |
|---|---|
| ![Menu](screenshots/1_menu.png) | ![Report](screenshots/3_report_card.png) |

| Enter marks | Class analysis | Rank list |
|---|---|---|
| ![Marks](screenshots/2_enter_marks.png) | ![Analysis](screenshots/4_class_analysis.png) | ![Rank](screenshots/5_rank_list.png) |

## 📄 License

This project was developed as part of a Python programming course assignment.
