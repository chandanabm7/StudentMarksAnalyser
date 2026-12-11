"""
╔══════════════════════════════════════════╗
║       STUDENT MARKS ANALYSER          ║
║   Track • Analyse • Grade • Report       ║
╚══════════════════════════════════════════╝
"""

import os
import sys
import json
import statistics
from datetime import datetime

# ─── ANSI Color Codes ────────────────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    ORANGE  = "\033[38;5;208m"

DATA_FILE = "student_data.json"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def hr(char="─", width=60, color=C.CYAN):
    print(f"{color}{char * width}{C.RESET}")

def banner():
    clear()
    w = 60
    title = "S T U D E N T   M A R K S   A N A L Y S E R"
    sub   = "Add  |  Analyse  |  Grade  |  Rank  |  Report"
    print()
    print(f"{C.MAGENTA}╔{'═' * w}╗{C.RESET}")
    print(f"{C.MAGENTA}║{C.RESET}{C.BOLD}{C.WHITE}{title.center(w)}{C.RESET}{C.MAGENTA}║{C.RESET}")
    print(f"{C.MAGENTA}║{C.RESET}{C.DIM}{sub.center(w)}{C.RESET}{C.MAGENTA}║{C.RESET}")
    print(f"{C.MAGENTA}╚{'═' * w}╝{C.RESET}")
    print()

# ─── Grade System ─────────────────────────────────────────────────────────────
GRADES = [
    (90, 100, "A+", "Outstanding",   C.CYAN),
    (80,  89, "A",  "Excellent",      C.GREEN),
    (70,  79, "B",  "Good",           C.GREEN),
    (60,  69, "C",  "Average",        C.YELLOW),
    (50,  59, "D",  "Below Average", C.ORANGE),
    (35,  49, "E",  "Poor",           C.RED),
    ( 0,  34, "F",  "Fail",           C.RED),
]

SUBJECTS_DEFAULT = ["Maths", "Science", "English", "History", "Computer"]

def get_grade(score):
    for lo, hi, gr, label, color in GRADES:
        if lo <= score <= hi:
            return gr, label, color
    return "F", "Fail", C.RED

def grade_color(grade):
    for _, _, g, _, color in GRADES:
        if g == grade:
            return color
    return C.WHITE

def bar(value, max_val=100, width=30, color=C.GREEN):
    filled = int(width * value / max(max_val, 1))
    return f"{color}{'█' * filled}{'░' * (width - filled)}{C.RESET}"

# ─── Data Layer ───────────────────────────────────────────────────────────────
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE) as f:
                return json.load(f)
        except Exception:
            pass
    return {"students": [], "subjects": SUBJECTS_DEFAULT[:], "class_name": "My Class"}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def find_student(data, name):
    for s in data["students"]:
        if s["name"].lower() == name.lower():
            return s
    return None

# ─── Input Helpers ────────────────────────────────────────────────────────────
def ask(prompt, default=None):
    result = input(f"  {C.YELLOW}➤  {prompt}{C.RESET}").strip()
    return result if result else default

def ask_int(prompt, lo=0, hi=100):
    while True:
        raw = ask(prompt)
        try:
            val = int(raw)
            if lo <= val <= hi:
                return val
            print(f"  {C.RED}✗ Enter a number between {lo} and {hi}.{C.RESET}")
        except (ValueError, TypeError):
            print(f"  {C.RED}✗ Please enter a valid number.{C.RESET}")

def confirm(prompt):
    return ask(prompt + " (y/n): ", "n").lower().startswith("y")

# ─── Feature: Add Student ─────────────────────────────────────────────────────
def add_student(data):
    banner()
    print(f"  {C.BOLD}{C.WHITE} ADD NEW STUDENT{C.RESET}")
    print()
    
    name = ask("Student name: ")
    if not name:
        print(f"  {C.RED}Name cannot be empty.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    if find_student(data, name):
        print(f"  {C.YELLOW} Student '{name}' already exists.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    roll = ask("Roll number (optional): ", "")
    
    student = {
        "name": name,
        "roll": roll,
        "marks": {},
        "added_on": datetime.now().strftime("%Y-%m-%d")
    }
    data["students"].append(student)
    save_data(data)
    print()
    print(f"  {C.GREEN}✓ Student '{name}' added successfully!{C.RESET}")
    input(f"\n  {C.CYAN}Press Enter to continue...{C.RESET}")

# ─── Feature: Enter Marks ─────────────────────────────────────────────────────
def enter_marks(data):
    banner()
    print(f"  {C.BOLD}{C.WHITE} ENTER / UPDATE MARKS{C.RESET}")
    print()
    
    if not data["students"]:
        print(f"  {C.RED}No students found. Add students first.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    print(f"  {C.BOLD}Students:{C.RESET}")
    for i, s in enumerate(data["students"], 1):
        total_sub = len(data["subjects"])
        entered   = len(s.get("marks", {}))
        status    = f"{C.GREEN}✓{C.RESET}" if entered == total_sub else f"{C.YELLOW}{entered}/{total_sub}{C.RESET}"
        print(f"  {C.DIM}[{i:2}]{C.RESET}  {s['name']:<20}  {status}")
    
    print()
    name = ask("Enter student name (or number): ")
    
    # Allow number input
    student = None
    if name and name.isdigit():
        idx = int(name) - 1
        if 0 <= idx < len(data["students"]):
            student = data["students"][idx]
    if not student:
        student = find_student(data, name)
    
    if not student:
        print(f"  {C.RED}Student not found.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    print()
    print(f"  {C.BOLD}Entering marks for: {C.CYAN}{student['name']}{C.RESET}")
    print(f"  {C.DIM}(Max marks: 100 per subject){C.RESET}")
    print()
    
    for subject in data["subjects"]:
        existing = student["marks"].get(subject, "")
        hint     = f" [current: {existing}]" if existing != "" else ""
        marks    = ask_int(f"{subject}{hint}: ", 0, 100)
        student["marks"][subject] = marks
    
    save_data(data)
    print()
    print(f"  {C.GREEN}✓ Marks saved for {student['name']}!{C.RESET}")
    input(f"\n  {C.CYAN}Press Enter to continue...{C.RESET}")

# ─── Feature: View Student Report ─────────────────────────────────────────────
def view_student_report(data):
    banner()
    print(f"  {C.BOLD}{C.WHITE} STUDENT REPORT CARD{C.RESET}")
    print()
    
    if not data["students"]:
        print(f"  {C.RED}No students found.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    for i, s in enumerate(data["students"], 1):
        print(f"  {C.DIM}[{i}]{C.RESET}  {s['name']}")
    print()
    
    name = ask("Enter student name or number: ")
    student = None
    if name and name.isdigit():
        idx = int(name) - 1
        if 0 <= idx < len(data["students"]):
            student = data["students"][idx]
    if not student:
        student = find_student(data, name)
    
    if not student:
        print(f"  {C.RED}Student not found.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    marks = student.get("marks", {})
    if not marks:
        print(f"  {C.YELLOW}No marks entered yet for {student['name']}.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    scores     = list(marks.values())
    total      = sum(scores)
    max_total  = len(scores) * 100
    percentage = round((total / max_total) * 100, 1) if max_total else 0
    avg        = round(statistics.mean(scores), 1) if scores else 0
    best_sub   = max(marks, key=marks.get)
    worst_sub  = min(marks, key=marks.get)
    overall_g, overall_l, overall_c = get_grade(percentage)
    
    clear()
    banner()
    print(f"  {C.MAGENTA}{'═'*58}{C.RESET}")
    print(f"  {C.BOLD}{C.WHITE}REPORT CARD{C.RESET}                       "
          f"Date: {C.DIM}{datetime.now().strftime('%d %b %Y')}{C.RESET}")
    print(f"  {C.MAGENTA}{'═'*58}{C.RESET}")
    print(f"  {C.BOLD}Name  :{C.RESET}  {C.CYAN}{student['name']}{C.RESET}")
    if student.get("roll"):
        print(f"  {C.BOLD}Roll  :{C.RESET}  {student['roll']}")
    print(f"  {C.BOLD}Class :{C.RESET}  {data['class_name']}")
    print()
    hr("─")
    print(f"  {'Subject':<18}  {'Marks':>5}  {'/ 100':>5}  {'Grade':>5}  Bar")
    hr("─")
    
    for sub, score in marks.items():
        g, _, gc = get_grade(score)
        b        = bar(score, 100, 20, gc)
        print(f"  {sub:<18}  {gc}{score:>5}{C.RESET}  {C.DIM}{'/ 100':>5}{C.RESET}  "
              f"{gc}{g:>5}{C.RESET}  {b}")
    
    hr("─")
    print(f"  {'TOTAL':<18}  {C.BOLD}{C.WHITE}{total:>5}{C.RESET}  "
          f"{C.DIM}{f'/ {max_total}':>5}{C.RESET}")
    print(f"  {'PERCENTAGE':<18}  {overall_c}{C.BOLD}{percentage:>4}%{C.RESET}")
    print(f"  {'AVERAGE':<18}  {C.YELLOW}{avg:>5}{C.RESET}")
    print(f"  {'GRADE':<18}  {overall_c}{C.BOLD}{overall_g:>5}{C.RESET}  "
          f"{overall_c}{overall_l}{C.RESET}")
    hr("─")
    print()
    print(f"  {C.GREEN}★ Best Subject  :{C.RESET}  {best_sub}  ({marks[best_sub]}/100)")
    print(f"  {C.RED}✗ Needs Work    :{C.RESET}  {worst_sub}  ({marks[worst_sub]}/100)")
    print()
    
    # Percentage bar
    print(f"  Overall:  {bar(percentage, 100, 36, overall_c)}  {overall_c}{percentage}%{C.RESET}")
    print()
    hr("═")
    
    input(f"\n  {C.CYAN}Press Enter to continue...{C.RESET}")

# ─── Feature: Class Analysis ──────────────────────────────────────────────────
def class_analysis(data):
    banner()
    print(f"  {C.BOLD}{C.WHITE} CLASS ANALYSIS{C.RESET}  —  {C.DIM}{data['class_name']}{C.RESET}")
    print()
    
    students_with_marks = [s for s in data["students"] if s.get("marks")]
    
    if not students_with_marks:
        print(f"  {C.RED}No marks data found.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    subjects = data["subjects"]
    
    # Per-subject stats
    print(f"  {C.BOLD}Subject-wise Statistics:{C.RESET}")
    print()
    print(f"  {'Subject':<18}  {'Avg':>5}  {'Max':>5}  {'Min':>5}  {'Pass%':>6}  Bar")
    hr("─")
    
    subject_avgs = {}
    for sub in subjects:
        sub_marks = [s["marks"][sub] for s in students_with_marks if sub in s.get("marks", {})]
        if not sub_marks:
            continue
        avg     = round(statistics.mean(sub_marks), 1)
        mx      = max(sub_marks)
        mn      = min(sub_marks)
        passing = sum(1 for m in sub_marks if m >= 35)
        pass_pct= round((passing / len(sub_marks)) * 100, 1)
        
        subject_avgs[sub] = avg
        avg_c = C.GREEN if avg >= 70 else C.YELLOW if avg >= 50 else C.RED
        
        print(f"  {sub:<18}  {avg_c}{avg:>5}{C.RESET}  {C.GREEN}{mx:>5}{C.RESET}  "
              f"{C.RED}{mn:>5}{C.RESET}  {C.CYAN}{pass_pct:>5}%{C.RESET}  "
              f"{bar(avg, 100, 15, avg_c)}")
    
    print()
    hr("─")
    
    # Overall class stats
    all_percentages = []
    grade_counts    = {}
    for s in students_with_marks:
        m   = s["marks"]
        sc  = list(m.values())
        tot = sum(sc)
        mx  = len(sc) * 100
        pct = round((tot / mx) * 100, 1) if mx else 0
        all_percentages.append(pct)
        g, _, _ = get_grade(pct)
        grade_counts[g] = grade_counts.get(g, 0) + 1
    
    class_avg  = round(statistics.mean(all_percentages), 1) if all_percentages else 0
    class_max  = max(all_percentages) if all_percentages else 0
    class_min  = min(all_percentages) if all_percentages else 0
    passing    = sum(1 for p in all_percentages if p >= 35)
    pass_rate  = round((passing / len(all_percentages)) * 100, 1)
    
    # Top & bottom students
    ranked = sorted(
        students_with_marks,
        key=lambda s: sum(s["marks"].values()) / max(len(s["marks"]), 1),
        reverse=True
    )
    
    print()
    print(f"  {C.BOLD}Class Overview:{C.RESET}")
    print()
    print(f"  Total Students  : {C.CYAN}{len(students_with_marks)}{C.RESET}")
    print(f"  Class Average   : {C.GREEN if class_avg >= 70 else C.YELLOW}{class_avg}%{C.RESET}")
    print(f"  Highest Score   : {C.GREEN}{class_max}%{C.RESET}")
    print(f"  Lowest Score    : {C.RED}{class_min}%{C.RESET}")
    print(f"  Pass Rate       : {C.GREEN if pass_rate >= 70 else C.YELLOW}{pass_rate}%{C.RESET}")
    print()
    
    # Grade distribution
    print(f"  {C.BOLD}Grade Distribution:{C.RESET}")
    for lo, hi, g, label, color in GRADES:
        cnt = grade_counts.get(g, 0)
        b   = bar(cnt, len(students_with_marks), 20, color) if cnt else f"{C.DIM}{'░'*20}{C.RESET}"
        print(f"  {color}{g:>3}{C.RESET}  ({label:<20}) {b}  {color}{cnt}{C.RESET}")
    
    print()
    print(f"  {C.BOLD}Top 3 Students:{C.RESET}")
    medals = ["1st", "2nd", "3rd"]
    for i, s in enumerate(ranked[:3]):
        sc  = list(s["marks"].values())
        pct = round((sum(sc) / (len(sc) * 100)) * 100, 1)
        g, _, gc = get_grade(pct)
        print(f"  {medals[i]}  {C.BOLD}{s['name']:<20}{C.RESET}  {gc}{pct}%  {g}{C.RESET}")
    
    print()
    print(f"  {C.BOLD}Needs Attention:{C.RESET}")
    for s in ranked[-3:][::-1]:
        sc  = list(s["marks"].values())
        pct = round((sum(sc) / (len(sc) * 100)) * 100, 1)
        g, _, gc = get_grade(pct)
        if pct < 60:
            print(f"  {C.RED}{C.RESET}  {s['name']:<20}  {gc}{pct}%  {g}{C.RESET}")
    
    print()
    input(f"  {C.CYAN}Press Enter to continue...{C.RESET}")

# ─── Feature: Rank List ───────────────────────────────────────────────────────
def rank_list(data):
    banner()
    print(f"  {C.BOLD}{C.WHITE} CLASS RANK LIST{C.RESET}")
    print()
    
    students_with_marks = [s for s in data["students"] if s.get("marks")]
    if not students_with_marks:
        print(f"  {C.RED}No marks data available.{C.RESET}")
        input(f"  {C.CYAN}Press Enter...{C.RESET}")
        return
    
    ranked = []
    for s in students_with_marks:
        m   = s["marks"]
        sc  = list(m.values())
        tot = sum(sc)
        mx  = len(sc) * 100
        pct = round((tot / mx) * 100, 1) if mx else 0
        ranked.append((s["name"], pct, tot, mx))
    
    ranked.sort(key=lambda x: -x[1])
    
    medals = ["*  ", "*  ", "*  "] + ["   "] * 100
    
    print(f"  {'Rank':<4}  {'Name':<20}  {'Total':>7}  {'Percent':>8}  {'Grade':>5}  {'Bar'}")
    hr("─")
    
    for i, (name, pct, tot, mx) in enumerate(ranked):
        g, _, gc = get_grade(pct)
        b        = bar(pct, 100, 18, gc)
        medal    = medals[i]
        rank_c   = C.YELLOW if i == 0 else C.WHITE if i < 3 else C.DIM
        print(f"  {medal} {rank_c}#{i+1:<3}{C.RESET}  "
              f"{C.BOLD}{name:<20}{C.RESET}  "
              f"{C.WHITE}{tot:>4}/{mx:<4}{C.RESET}  "
              f"{gc}{pct:>7}%{C.RESET}  "
              f"{gc}{g:>5}{C.RESET}  {b}")
    
    print()
    input(f"  {C.CYAN}Press Enter to continue...{C.RESET}")

# ─── Feature: Manage Subjects & Class ────────────────────────────────────────
def manage_settings(data):
    banner()
    print(f"  {C.BOLD}{C.WHITE} SETTINGS{C.RESET}")
    print()
    print(f"  {C.CYAN}[1]{C.RESET}  Set class name  (current: {C.YELLOW}{data['class_name']}{C.RESET})")
    print(f"  {C.CYAN}[2]{C.RESET}  View/edit subjects  ({len(data['subjects'])} subjects)")
    print(f"  {C.CYAN}[3]{C.RESET}  Remove a student")
    print(f"  {C.CYAN}[4]{C.RESET}  Clear all data")
    print(f"  {C.CYAN}[5]{C.RESET}  Back")
    print()
    
    choice = ask("Choice: ")
    
    if choice == "1":
        name = ask(f"Class name [{data['class_name']}]: ") or data["class_name"]
        data["class_name"] = name
        save_data(data)
        print(f"  {C.GREEN}✓ Class name updated.{C.RESET}")
    
    elif choice == "2":
        print()
        print(f"  {C.BOLD}Current subjects:{C.RESET}")
        for i, s in enumerate(data["subjects"], 1):
            print(f"  {C.DIM}[{i}]{C.RESET}  {s}")
        print()
        print(f"  {C.CYAN}[a]{C.RESET}  Add subject  |  {C.RED}[d]{C.RESET}  Delete subject")
        c2 = ask("Choice: ")
        if c2 == "a":
            sub = ask("New subject name: ")
            if sub and sub not in data["subjects"]:
                data["subjects"].append(sub)
                save_data(data)
                print(f"  {C.GREEN}✓ Added '{sub}'.{C.RESET}")
        elif c2 == "d":
            sub = ask("Subject to remove: ")
            if sub in data["subjects"]:
                data["subjects"].remove(sub)
                save_data(data)
                print(f"  {C.GREEN}✓ Removed '{sub}'.{C.RESET}")
    
    elif choice == "3":
        for i, s in enumerate(data["students"], 1):
            print(f"  {C.DIM}[{i}]{C.RESET}  {s['name']}")
        name = ask("Student name to remove: ")
        s    = find_student(data, name)
        if s and confirm(f"Remove {s['name']}?"):
            data["students"].remove(s)
            save_data(data)
            print(f"  {C.GREEN}✓ Removed.{C.RESET}")
    
    elif choice == "4":
        if confirm(" This will delete ALL student data. Are you sure?"):
            data["students"] = []
            save_data(data)
            print(f"  {C.GREEN}✓ All data cleared.{C.RESET}")
    
    input(f"\n  {C.CYAN}Press Enter to continue...{C.RESET}")

# ─── Feature: Quick Stats ─────────────────────────────────────────────────────
def quick_stats(data):
    students = data["students"]
    total    = len(students)
    with_m   = sum(1 for s in students if s.get("marks"))
    
    print(f"  {C.DIM}Students: {C.CYAN}{total}{C.RESET}  "
          f"{C.DIM}|  Marks entered: {C.YELLOW}{with_m}/{total}{C.RESET}  "
          f"{C.DIM}|  Subjects: {C.MAGENTA}{len(data['subjects'])}{C.RESET}  "
          f"{C.DIM}|  Class: {C.WHITE}{data['class_name']}{C.RESET}")
    print()

# ─── Main Menu ────────────────────────────────────────────────────────────────
def main_menu(data):
    banner()
    quick_stats(data)
    
    print(f"  {C.BOLD}{C.WHITE}MAIN MENU{C.RESET}")
    print()
    
    menu = [
        ("1", "Add Student",         C.GREEN),
        ("2", "Enter / Update Marks", C.YELLOW),
        ("3", "View Student Report",  C.CYAN),
        ("4", "Class Analysis",       C.MAGENTA),
        ("5", "Rank List",            C.ORANGE),
        ("6", "Settings",             C.BLUE),
        ("7", "Exit",                  C.RED),
    ]
    
    for key, label, color in menu:
        print(f"  {color}[{key}]{C.RESET}  {label}")
    
    print()
    return ask("Choose an option: ")

def goodbye():
    clear()
    banner()
    print(f"\n  {C.BOLD}{C.MAGENTA}Thank you for using Student Marks Analyser! {C.RESET}\n")
    import time; time.sleep(1.5)
    clear()

def main():
    data = load_data()
    
    while True:
        choice = main_menu(data)
        
        if choice == "1":
            add_student(data)
        elif choice == "2":
            enter_marks(data)
        elif choice == "3":
            view_student_report(data)
        elif choice == "4":
            class_analysis(data)
        elif choice == "5":
            rank_list(data)
        elif choice == "6":
            manage_settings(data)
        elif choice == "7":
            goodbye()
            sys.exit(0)
        else:
            print(f"  {C.RED}Invalid choice.{C.RESET}")
            import time; time.sleep(0.8)
        
        # Reload data in case of changes
        data = load_data()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {C.YELLOW}Goodbye! {C.RESET}\n")
        sys.exit(0)
