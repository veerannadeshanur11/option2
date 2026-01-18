from attendance import attendance_status

def test_attendance():
    assert attendance_status(100, 80) == "Eligible"
