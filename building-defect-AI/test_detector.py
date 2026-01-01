# test_detector.py
from detector import detect_crack
result = detect_crack("data/Positive/00001.jpg")
print(result)  # → {"status": "defect", "defects": [...]}