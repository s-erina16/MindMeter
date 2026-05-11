# ---------- IMPORTS ----------
import csv
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

FILE_NAME = "students_data.csv"

# ---------- STUDY LEVEL FUNCTION ----------
# Rules:
# >= 65  -> Excellent
# >= 50  -> Good
# >= 35  -> Average
# < 35   -> Poor
def study_level(mark):
    if mark >= 65:
        return "Excellent"
    elif mark >= 50:
        return "Good"
    elif mark >= 35:
        return "Average"
    else:
        return "Poor"

# ---------- IMPROVEMENT CHECK ----------
def improvement_status(int1, int2):
    if int2 > int1:
        return "Improving"
    elif int2 < int1:
        return "Decreasing"
    else:
        return "Stable"

# ---------- OVERALL STUDENT STATUS ----------
def overall_status(level1, level2):
    if level1 == "Excellent" and level2 == "Excellent":
        return "Excellent Consistency"
    elif level2 in ["Good", "Excellent"] and level1 in ["Average", "Poor"]:
        return "Improving Well"
    elif level2 == "Average":
        return "Moderate Performance"
    else:
        return "Needs Attention"
    
# ---------- VISUALIZATION FUNCTION ----------
def show_visuals(int1, int2, subject="C THEORY"):

    fig, ax = plt.subplots()
    ax.set_ylim(0, max(int1, int2) + 15)
    ax.set_ylabel("Marks")
    ax.set_xlabel("Internals")
    ax.set_title(f"{subject} – Animated Performance")

    bars = ax.bar(
        ["Internal 1", "Internal 2"],
        [int1, int1],
        color=["steelblue", "steelblue"]
    )

    value_text = ax.text(1, int1 + 1, f"{int1}", ha="center", fontsize=11)
    arrow_text = ax.text(
        0.5, ax.get_ylim()[1] - 5,
        "", ha="center", fontsize=14
    )

    # ✅ Smooth float animation
    frames = np.linspace(int1, int2, 40)

    def animate(frame):
        bars[1].set_height(frame)
        value_text.set_text(f"{frame:.1f}")
        value_text.set_y(frame + 1)

        if int2 > int1:
            bars[1].set_color("green")
            arrow_text.set_text("↑ Improving Performance")
        elif int2 < int1:
            bars[1].set_color("red")
            arrow_text.set_text("↓ Decreasing Performance")
        else:
            bars[1].set_color("orange")
            arrow_text.set_text("→ Stable Performance")

        return bars

    anim = FuncAnimation(
        fig,
        animate,
        frames=frames,
        interval=60,
        repeat=False
    )

    plt.show()

# ---------- INPUT SINGLE STUDENT ----------
search_roll = input("Enter Roll Number: ").strip()
found = False

with open(FILE_NAME, 'r', encoding='utf-8-sig') as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["Roll_No"] == search_roll:
            found = True

            # Read marks
            int1 = float(row["Int1_C_Theory"])
            int2 = float(row["Int2_C_Theory"])
            assignment = float(row["Theory_Assignment"])
            lab = float(row["C_Lab_Internal"])
            attendance = float(row["Attendance"])

            # Study levels
            level_int1 = study_level(int1)
            level_int2 = study_level(int2)

            # Progress & overall status
            progress = improvement_status(int1, int2)
            final_status = overall_status(level_int1, level_int2)

            # ---------- OUTPUT ----------
            print("\n📘 STUDENT ACADEMIC ANALYSIS REPORT")
            print("-" * 45)
            print("Roll No:", search_roll)
            print("\nC THEORY:")
            print("Internal-1 Marks:", int1, "| Level:", level_int1)
            print("Internal-2 Marks:", int2, "| Level:", level_int2)
            print("Progress Status:", progress)

            print("\nOTHER DETAILS:")
            print("Theory Assignment:", assignment)
            print("C Lab Internal:", lab)
            print("Attendance:", attendance, "%")

            print("\nOVERALL STUDENT STATUS:")
            print(final_status)
            print("-" * 45)

            show_visuals(int1, int2, "C THEORY")

            break

if not found:
    print("\n❌ Roll Number not found in dataset.")