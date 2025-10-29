# Create dictionaries for room numbers, instructors, and meeting times
instructors = {
    "CSC101": "Haynes",
    "CSC102": "Alvarado",
    "CSC103": "Rich",
    "NET110": "Burke",
    "COM241": "Lee"
}

meeting_times = {
    "CSC101": "8:00 a.m.",
    "CSC102": "9:00 a.m.",
    "CSC103": "10:00 a.m.",
    "NET110": "11:00 a.m.",
    "COM241": "1:00 p.m."
}
room_numbers = {
    "CSC101": "3004",
    "CSC102": "4501",
    "CSC103": "6755",
    "NET110": "1244",
    "COM241": "1411"
}

# User prompt
course = input("Enter a course number: ")

# Retrieve and display course information
room = room_numbers.get(course, "Unknown")
instructor = instructors.get(course, "Unknown")
time = meeting_times.get(course, "Unknown")

print("Course:", course)
print("Room Number:", room)
print("Instructor:", instructor)
print("Meeting Time:", time)
