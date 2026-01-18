def attendance_status(classes_held, classes_attended):
    percentage = (classes_attended / classes_held) * 100
    return "Eligible" if percentage >= 75 else "Not Eligible"

if __name__ == "__main__":
    print("Status:", attendance_status(100, 80))
