# ================================
# STUDENT ATTENDANCE ORGANIZER
# ================================
# Topics:
# read(n) | readlines()
# Looping Through a File Line by Line
# Filtering Lines with Conditions
# Copying Selected Lines to a New File

print("================================")
print("STUDENT ATTENDANCE ORGANIZER")
print("================================")

# ------------------------------------------------
# SETUP — CREATE A SAMPLE ATTENDANCE FILE
# ------------------------------------------------

attendance = [
    "PRESENT: Aarav\n",
    "ABSENT: Riya\n",
    "PRESENT: Karan\n",
    "LATE: Meera\n",
    "ABSENT: Rahul\n",
    "PRESENT: Ananya\n",
    "LATE: Arjun\n"
]

file = open("attendance.txt", "w")
file.writelines(attendance)
file.close()

print("Sample file 'attendance.txt' created successfully.")

# ------------------------------------------------
# PART 1 — read(n)
# ------------------------------------------------

print("\nPART 1: Preview Attendance File")

file = open("attendance.txt", "r")
preview = file.read(35)
file.close()

print("First 35 characters:")
print(preview)

# ------------------------------------------------
# PART 2 — readlines()
# ------------------------------------------------

print("\nPART 2: Read All Records")

file = open("attendance.txt", "r")
lines = file.readlines()
file.close()

print("Total Records:", len(lines))

for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())

# ------------------------------------------------
# PART 3 — LOOP THROUGH FILE
# ------------------------------------------------

print("\nPART 3: Reading Line by Line")

file = open("attendance.txt", "r")

for line in file:
    print("Record:", line.strip())

file.close()

# ------------------------------------------------
# PART 4 — FILTER RECORDS
# ------------------------------------------------

print("\nPART 4: Filter Attendance")

file = open("attendance.txt", "r")

for line in file:
    if line.startswith("ABSENT"):
        print("Absent:", line.strip())
    else:
        print("Present/Late:", line.strip())

file.close()

# ------------------------------------------------
# PART 5 — COPY PRESENT STUDENTS
# ------------------------------------------------

print("\nPART 5: Save Present Students")

file = open("attendance.txt", "r")
lines = file.readlines()
file.close()

output = open("present-students.txt", "w")

for line in lines:
    if line.startswith("PRESENT"):
        output.write(line)

output.close()

print("Present students saved to 'present-students.txt'.")

# ------------------------------------------------
# PART 6 — DISPLAY NEW FILE
# ------------------------------------------------

print("\nPresent Students:")

file = open("present-students.txt", "r")

for line in file:
    print(line.strip())

file.close()

# ------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------

print("\n================================")
print("ATTENDANCE ORGANIZER SUMMARY")
print("================================")
print("read(n): Previewed the attendance file.")
print("readlines(): Stored all records in a list.")
print("Loop: Read each record one by one.")
print("Condition: Filtered absent students.")
print("Copy: Saved present students into a new file.")
print("================================")