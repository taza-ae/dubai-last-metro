import csv
from pathlib import Path

with Path("data.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
day = [r for r in rows if r["day"] == "Mon–Thu"]
assert len(day) == len(set((r["origin"], r["destination"]) for r in day)) == 1520
for cutoff in ("22:30:00", "23:00:00", "23:30:00", "23:45:00"):
    valid = [r for r in day if r["last"] >= cutoff]
    print(cutoff, len(valid), "station pairs from", len({r["origin"] for r in valid}), "origins")
assert sum(r["last"] >= "23:30:00" for r in day) == 532

with Path("inputs/metro.csv").open(encoding="utf-8") as f:
    trains = [r for r in csv.DictReader(f) if r["service"] == "T5"]
direct = []
for t in trains:
    stops = t["stops"].split("|")
    if "Airport Terminal 3" in stops and "EXPO 2020" in stops:
        i = stops.index("Airport Terminal 3")
        if i < stops.index("EXPO 2020"):
            direct.append(int(t["departures"].split()[i]))
assert len(direct) == 134 and max(direct) == 22*3600 + 52*60 + 27
print("Last direct service from Airport Terminal 3 to EXPO 2020 at 22:52 in the snapshot")
