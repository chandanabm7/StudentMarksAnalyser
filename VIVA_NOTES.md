# 📝 Viva Notes — Student Marks Analyser

## Project Overview
Student Marks Analyser is a Python CLI application that allows teachers to add students, enter subject-wise marks, view individual report cards, analyse class performance, and generate a rank list — all stored persistently in a JSON file.

---

## Key Concepts to Explain

### 1. JSON File Storage (Persistence)
- Data is stored in `student_data.json` using `json.dump()` (write) and `json.load()` (read)
- Every add/update immediately saves to disk so data survives program restarts
- File is created automatically on first run

### 2. Data Structure
```python
{
  "class_name": "My Class",
  "subjects": ["Maths", "Science", "English", "History", "Computer"],
  "students": [
    {
      "name": "Student Name",
      "roll": "01",
      "marks": {"Maths": 85, "Science": 90, ...},
      "added_on": "2025-01-01"
    }
  ]
}
```
- Nested dict/list structure models real-world relationships
- `marks` is a dict mapping subject name → score

### 3. Grading System
- Implemented as a list of tuples: `(min, max, grade, label, color)`
- Iterated to find the matching grade for any percentage
- Grades: A+ (90–100), A (80–89), B (70–79), C (60–69), D (50–59), E (35–49), F (0–34)

### 4. Statistics Module
- `statistics.mean(scores)` for average calculation
- Built-in; no installation needed

### 5. Sorting for Rank List
```python
sorted(students, key=lambda s: sum(s["marks"].values()) / len(s["marks"]), reverse=True)
```
- Lambda computes average mark per student
- `reverse=True` sorts descending (highest first)

### 6. Class Analysis
- Subject-wise: iterate all students for each subject, collect marks, compute mean/max/min
- Grade distribution: count how many students got each grade
- Pass rate: percentage of students scoring ≥ 35%

### 7. ANSI Terminal Colors
- Color constants in class `C` — green for good, yellow for average, red for poor
- Dynamic coloring based on percentage/grade makes output instantly readable

---

## OOP / Functional Design
- `C` class: color constants namespace
- Each feature is a separate function (single responsibility)
- `load_data()` / `save_data()` isolate file I/O from business logic

---

## Potential Viva Questions

**Q: Why JSON instead of a database?**
A: JSON is simple, human-readable, and requires no setup. For a small project, it's ideal. A real system would use SQLite or a full database.

**Q: How is the report card generated?**
A: Marks are retrieved from the student dict, totalled, percentage calculated, and each subject is mapped to a grade using the grading tuple list.

**Q: What happens if marks aren't entered for all subjects?**
A: `s.get("marks", {})` returns an empty dict safely. Analysis functions skip students with no marks.

**Q: How would you add a login system?**
A: Store hashed passwords (using `hashlib`) in the JSON alongside data, verify on startup.

**Q: What is `statistics.mean()` and why use it?**
A: It computes the arithmetic mean of a list. It's from the standard library, more readable than `sum(x)/len(x)`, and handles edge cases.

**Q: How does the rank list handle ties?**
A: `sorted()` in Python is stable — ties preserve insertion order. To handle explicitly, a secondary sort key (e.g., name alphabetically) could be added.
