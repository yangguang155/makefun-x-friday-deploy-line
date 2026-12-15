import os

ENTRY = "A Friday deploy is how you turn 'have a great weekend' into a threat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
