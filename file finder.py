import os

files = ["JULY.xlsx", "AUG.xlsx", "SEP.xlsx", "OCT.xlsx",
         "AUG-LH.xlsx", "SEP-LH.xlsx", "OCT-LH.xlsx"]

print("--- System Check ---")
for f in files:
    exists = os.path.isfile(f)
    status = "✅ Found" if exists else "❌ NOT FOUND"
    print(f"{status}: {os.path.abspath(f)}")
