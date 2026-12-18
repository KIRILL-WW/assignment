import json
from math import ceil


def parse_line(line):
    clean_line = line.rstrip("\r\n")
    parts = clean_line.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    fruit = parts[0].strip().lower()
    kg_str = parts[1].strip()

    if not kg_str.isdigit():
        raise ValueError("kg must be a whole number")

    kg = int(kg_str)
    if kg < 1 or kg > 500:
        raise ValueError("kg must be from 1 to 500")

    row_entry = (fruit, kg)
    return row_entry


def trucks_needed(kg):
    return ceil(kg / 100)


def load_totals(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            totals_map = json.load(f)
            return totals_map
    except FileNotFoundError:
        return {}


assert parse_line("apple,120\n") == ("apple", 120)
assert parse_line(" Pear , 45 ") == ("pear", 45)
assert trucks_needed(250) == 3
assert trucks_needed(200) == 2
assert trucks_needed(1) == 1
assert load_totals("no_such_file.json") == {}


totals = load_totals("totals.json")
lines = []
found = True

try:
    with open("today.csv", "r", encoding="utf-8") as f:
        f.readline()
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_kg = 0
    errors = []

    for line_num, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue

        try:
            fruit, kg = parse_line(line)
            totals[fruit] = totals.get(fruit, 0) + kg
            today_kg += kg
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")

    with open("errors.txt", "w", encoding="utf-8") as f:
        for err in errors:
            f.write(err + "\n")

    with open("totals.json", "w", encoding="utf-8") as f:
        json.dump(totals, f, indent=2)

    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_kg} kg\n")

    print(f"Accepted deliveries: {accepted}")
    print(f"Rejected deliveries: {rejected}")
    print(f"Kilograms today: {today_kg}")
    print(f"Trucks needed: {trucks_needed(today_kg)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_fruit = None
        top_kg = -1

        for fruit, total_kg in totals.items():
            print(f"{fruit}: {total_kg}")
            if total_kg > top_kg:
                top_kg = total_kg
                top_fruit = fruit

        print(f"Top fruit: {top_fruit} ({top_kg} kg)")
