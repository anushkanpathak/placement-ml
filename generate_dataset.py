import pandas as pd
import random

data = []

for _ in range(3000):

    # Academic
    cgpa = round(random.uniform(5.5, 9.8), 2)
    backlogs = random.randint(0, 5)
    attendance = random.randint(60, 100)

    # Technical Skills
    python = random.randint(0, 1)
    java = random.randint(0, 1)
    sql = random.randint(0, 1)
    dsa = random.randint(0, 1)
    dbms = random.randint(0, 1)
    os = random.randint(0, 1)
    ml = random.randint(0, 1)

    # Profile Strength
    projects = random.randint(0, 5)
    internship = random.randint(0, 1)
    hackathon = random.randint(0, 1)

    # ---- Placement logic (REALISTIC RULES) ----
    score = (
        cgpa * 1.8 +
        dsa * 10 +
        python * 6 +
        sql * 4 +
        ml * 5 +
        projects * 2 +
        internship * 12 +
        hackathon * 3 -
        backlogs * 6 +
        attendance * 0.05
    )

    selected = 1 if score > 45 else 0

    data.append([
        cgpa, backlogs, attendance,
        python, java, sql, dsa, dbms, os, ml,
        projects, internship, hackathon,
        selected
    ])

columns = [
    "CGPA", "Backlogs", "Attendance",
    "Python", "Java", "SQL", "DSA", "DBMS", "OS", "ML_Basics",
    "Projects_Count", "Internship", "Hackathon",
    "Selected"
]

df = pd.DataFrame(data, columns=columns)
df.to_csv("industry_placement_data.csv", index=False)

print("✅ Strong industry dataset created (3000 rows)")
