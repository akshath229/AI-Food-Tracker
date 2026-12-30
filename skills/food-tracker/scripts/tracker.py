#!/usr/bin/env python3
"""Read and update a local AI Food Tracker .xlsx without touching its formulas.

Needs Python 3.8+ and openpyxl (pip install openpyxl).

  tracker.py FILE create [--kcal 2000] [--protein 120]
  tracker.py FILE foods [SEARCH]
  tracker.py FILE add-food NAME --serving "1 pack (40g)" --kcal 152 --protein 4.8 --carbs 26 --fat 3 --fiber 4 --source Label
  tracker.py FILE log NAME --meal Snack --servings 1 [--date YYYY-MM-DD] [--notes TEXT]
  tracker.py FILE activity [--burned 2450] [--steps 9800] [--date YYYY-MM-DD]
  tracker.py FILE day [--date YYYY-MM-DD]
  tracker.py FILE targets --kcal 2000 --protein 120
  tracker.py FILE clear-samples
"""
import argparse, datetime as dt, math, os, sys, tempfile

try:
    import openpyxl
except ImportError:
    sys.exit("openpyxl is missing. Run: pip install openpyxl")

NUTRIENTS = ("kcal", "protein", "carbs", "fat", "fiber")


def amount(text):
    try:
        n = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a number")
    if not math.isfinite(n) or n < 0:
        raise argparse.ArgumentTypeError("must be zero or more")
    return n


def positive(text):
    n = amount(text)
    if n == 0:
        raise argparse.ArgumentTypeError("must be more than zero")
    return n


def day_arg(text):
    try:
        return dt.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError("use YYYY-MM-DD")


def as_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    try:
        return dt.datetime.strptime(str(v).strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def key(name):
    return str(name).strip().casefold()


def plain(text):
    return " ".join(str(text).split())


def put(ws, r, c, v):
    ws.cell(r, c).value = v
    if isinstance(v, str):
        ws.cell(r, c).data_type = "s"  # text stays text, even if it starts with "="


def first_empty(ws, cols=(1,)):
    for r in range(2, ws.max_row + 1):
        if all(ws.cell(r, c).value in (None, "") for c in cols):
            return r
    sys.exit(f"The {ws.title} tab is full. Nothing was saved.")


def food_table(wb):
    out = {}
    for row in wb["Food Database"].iter_rows(min_row=2, max_col=8, values_only=True):
        if row[0]:
            out.setdefault(key(row[0]), row)
    return out


def summary_row(ws, day, create):
    for r in range(2, ws.max_row + 1):
        if as_date(ws.cell(r, 1).value) == day:
            return r
    if not create:
        return None
    r = first_empty(ws)
    ws.cell(r, 1).value = dt.datetime.combine(day, dt.time())
    return r


def save(wb, path):
    wb.calculation.fullCalcOnLoad = True
    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=os.path.dirname(os.path.abspath(path)))
    os.close(fd)
    try:
        wb.save(tmp)
        os.replace(tmp, path)
    except PermissionError:
        sys.exit("Could not save. Close the file in Excel and try again. Nothing was saved.")
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def show_day(wb, day):
    foods, totals, missing = food_table(wb), [0.0] * 5, []
    print(day.isoformat())
    for row in wb["Daily Log"].iter_rows(min_row=2, max_col=5, values_only=True):
        if as_date(row[0]) != day or not row[3] or row[4] in (None, ""):
            continue
        food = foods.get(key(row[3]))
        if not food:
            missing.append(row[3])
            continue
        vals = [(food[i] or 0) * float(row[4]) for i in range(2, 7)]
        totals = [a + b for a, b in zip(totals, vals)]
        print(f"  {row[2]}: {row[3]} x {row[4]:g} = {vals[0]:.0f} kcal, {vals[1]:.1f} g protein")
    s, t = wb["Daily Summary"], wb["Settings"]
    print("Eaten: {:.0f} kcal, protein {:.1f} g, carbs {:.1f} g, fat {:.1f} g, fiber {:.1f} g".format(*totals))
    if t["B2"].value is not None:
        k = t["B2"].value - totals[0]
        print(f"Calories: {abs(k):.0f} kcal {'left' if k >= 0 else 'over target'}")
    if t["B3"].value is not None:
        g = t["B3"].value - totals[1]
        print(f"Protein: {abs(g):.1f} g {'left' if g >= 0 else 'over target'}")
    r = summary_row(s, day, False)
    burned, steps = (s.cell(r, 4).value, s.cell(r, 6).value) if r else (None, None)
    if steps is not None:
        print(f"Steps: {steps:.0f}")
    if missing:
        print("NOT COUNTED, not in Food Database: " + ", ".join(map(str, missing)))
    elif burned is None:
        print("Burned: not added yet")
    elif totals[0]:
        net = burned - totals[0]
        print(f"Burned: {burned:.0f} kcal, {'deficit' if net >= 0 else 'surplus'} {abs(net):.0f} kcal")


def create(path, kcal, protein):
    if os.path.exists(path):
        sys.exit(f"{path} already exists. Nothing was changed.")
    if not path.lower().endswith(".xlsx"):
        sys.exit("The file name must end in .xlsx.")
    if not os.path.isdir(os.path.dirname(os.path.abspath(path))):
        sys.exit("That folder does not exist.")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "food-tracker-template.xlsx")
    wb = openpyxl.load_workbook(src)
    for tab, cols in (("Daily Log", (1, 3, 4, 5, 11)), ("Daily Summary", (1, 4, 6)), ("Food Database", range(1, 9))):
        ws = wb[tab]
        for r in range(2, ws.max_row + 1):
            for c in cols:
                ws.cell(r, c).value = None
    t = wb["Settings"]
    t["B2"].value, t["B3"].value, t["C2"].value, t["C3"].value = kcal, protein, None, None
    for r in range(4, t.max_row + 1):
        if str(t.cell(r, 1).value or "").startswith("2. "):
            t.cell(r, 1).value = "2. This sheet starts empty. Foods are added as you log them."
    save(wb, path)
    print(f"Created {os.path.abspath(path)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("foods"); a.add_argument("search", nargs="?", default="")
    a = sub.add_parser("add-food"); a.add_argument("name"); a.add_argument("--serving", required=True)
    for n in NUTRIENTS:
        a.add_argument("--" + n, type=amount, required=True)
    a.add_argument("--source", choices=("Label", "Estimate"), required=True)
    a = sub.add_parser("log"); a.add_argument("name")
    a.add_argument("--meal", choices=("Breakfast", "Lunch", "Dinner", "Snack"), required=True)
    a.add_argument("--servings", type=positive, required=True); a.add_argument("--notes", default="")
    a.add_argument("--date", type=day_arg, default=dt.date.today())
    a = sub.add_parser("activity"); a.add_argument("--burned", type=positive); a.add_argument("--steps", type=amount)
    a.add_argument("--date", type=day_arg, default=dt.date.today())
    a = sub.add_parser("day"); a.add_argument("--date", type=day_arg, default=dt.date.today())
    a = sub.add_parser("targets"); a.add_argument("--kcal", type=positive, required=True); a.add_argument("--protein", type=positive, required=True)
    sub.add_parser("clear-samples")
    a = sub.add_parser("create"); a.add_argument("--kcal", type=positive); a.add_argument("--protein", type=positive)
    o = p.parse_args()

    if o.cmd == "create":
        return create(o.file, o.kcal, o.protein)
    if not os.path.isfile(o.file):
        sys.exit(f"File not found: {o.file}")
    wb = openpyxl.load_workbook(o.file)
    for tab in ("Settings", "Daily Summary", "Daily Log", "Food Database"):
        if tab not in wb.sheetnames:
            sys.exit(f"This is not the tracker sheet: the {tab} tab is missing.")
    foods, log, summ = food_table(wb), wb["Daily Log"], wb["Daily Summary"]

    if o.cmd == "foods":
        for k, f in foods.items():
            if key(o.search) in k:
                print(f"{f[0]} | {f[1]} | {f[2]:g} kcal, {f[3]:g} g protein | {f[7] or ''}")
        return
    if o.cmd == "day":
        return show_day(wb, o.date)
    if o.cmd == "add-food":
        name = plain(o.name)
        if not name:
            sys.exit("The food needs a name. Nothing was saved.")
        if key(name) in foods:
            sys.exit(f"{foods[key(name)][0]} is already in the list. Nothing was saved.")
        ws = wb["Food Database"]; r = first_empty(ws)
        for c, v in enumerate([name, plain(o.serving)] + [getattr(o, n) for n in NUTRIENTS] + [o.source], 1):
            put(ws, r, c, v)
        save(wb, o.file); print(f"Added {name}.")
        return
    if o.cmd == "log":
        food = foods.get(key(o.name))
        if not food:
            sys.exit(f"{o.name} is not in Food Database. Add it first with add-food. Nothing was saved.")
        r = first_empty(log, (1, 3, 4, 5))
        for c, v in ((1, dt.datetime.combine(o.date, dt.time())), (3, o.meal), (4, food[0]), (5, o.servings), (11, plain(o.notes) or None)):
            put(log, r, c, v)
        summary_row(summ, o.date, True)
    elif o.cmd == "activity":
        if o.burned is None and o.steps is None:
            sys.exit("Give --burned, --steps or both.")
        r = summary_row(summ, o.date, True)
        if o.burned is not None:
            summ.cell(r, 4).value = o.burned
        if o.steps is not None:
            summ.cell(r, 6).value = o.steps
    elif o.cmd == "targets":
        wb["Settings"]["B2"].value, wb["Settings"]["B3"].value = o.kcal, o.protein
        save(wb, o.file); print("Targets saved.")
        return
    elif o.cmd == "clear-samples":
        rows = [r for r in range(2, log.max_row + 1) if log.cell(r, 11).value == "Sample row"]
        sample = {as_date(log.cell(r, 1).value) for r in rows}
        for r in rows:
            for c in (1, 3, 4, 5, 11):
                log.cell(r, c).value = None
        used = {as_date(log.cell(r, 1).value) for r in range(2, log.max_row + 1)}
        for r in range(2, summ.max_row + 1):
            d = as_date(summ.cell(r, 1).value)
            if d in sample and d not in used:
                for c in (1, 4, 6):
                    summ.cell(r, c).value = None
        save(wb, o.file); print(f"Cleared {len(rows)} sample rows.")
        return
    save(wb, o.file)
    print("Saved."); show_day(wb, o.date)


if __name__ == "__main__":
    main()
