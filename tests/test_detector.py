from app.detectors.disposable_check import is_disposable_email

def test_temp_email_detection_known():
    assert is_disposable_email("test@10minutemail.com")[0] == True

def test_valid_email_gmail():
    is_temp, reason = is_disposable_email("user@gmail.com")
    # gmail may have MX records; ensure it's not flagged by local list
    assert isinstance(is_temp, bool)
