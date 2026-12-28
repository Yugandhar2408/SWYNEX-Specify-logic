import csv

with open("practice-data.csv", newline="") as f:
  rows = list(csv.DictReader(f))

passed = 0
for r in rows:
  res, en, a, b = (
      int(r["reset"]),
      int(r["enable"]),
      int(r["input_a"]),
      int(r["input_b"]),
  )
  exp = int(r["expected_output"])
  obs = (1 - res) & en & a & b
  if obs == exp:
    passed += 1

print(f"Verified {passed}/{len(rows)} rows PASS")