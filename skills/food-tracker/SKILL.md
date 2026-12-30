---
name: food-tracker
description: Logs meals, nutrition labels, calories burned and steps to the user's AI Food Tracker spreadsheet, in Google Sheets or a local or attached Excel file. Use when they send a photo of food or a nutrition label, a workout or step app screenshot, say what they ate and want it tracked, or ask to set up a food tracker.
---

# Food tracker

Turn photos and short messages into rows in the user's food tracker sheet.

## Find the sheet

- **Google Sheets:** use the sheet they linked, through whatever Google Sheets or Drive tool you have. If it is off, ask them to turn it on. Edit that sheet; do not create a new one.
- **Excel file on this device, in a synced folder, or attached:** use `scripts/tracker.py` in this skill's folder (see below). If the file was attached, send the updated file back and remind them to use it next time.
- **No sheet yet:** see "Create a new one".

## Create a new one

Ask two things in one short message, then wait: where to create it (Google Drive, OneDrive, a folder on this device, or somewhere else), and their daily calorie and protein targets, which they can skip. Offer only places you can really create and edit files in right now.

- **On this device, or as a file to download:** run `python scripts/tracker.py FILE create`, adding `--kcal` and `--protein` if they gave targets.
- **Google Sheets or another online spreadsheet:** follow `references/new-sheet.md`.

The new sheet starts empty. Read it back, give them the link or location, and ask for their first meal. If you cannot create it where they chose, say so and offer another place. Do not pick targets for them.

## Local Excel files

Run the script instead of editing cells yourself. It finds the right row, keeps the formulas, and prints the day's totals. Run it with `--help` for every option.

```
python scripts/tracker.py FILE foods egg
python scripts/tracker.py FILE add-food "Masala Oats Pack" --serving "1 pack (40g)" --kcal 152 --protein 4.8 --carbs 26 --fat 3 --fiber 4 --source Label
python scripts/tracker.py FILE log "Masala Oats Pack" --meal Snack --servings 1
python scripts/tracker.py FILE activity --burned 2450 --steps 9800
python scripts/tracker.py FILE day
```

It needs Python and `openpyxl`. The file must be closed in Excel. Totals inside the file refresh when it is next opened in Excel or Google Sheets, so take today's totals from the script's output.

If you cannot run Python, edit the file with your own spreadsheet tool and follow the rules below.

## The sheet

| Tab | Type into | Leave alone (formulas) |
|---|---|---|
| Settings | B2 calorie target, B3 protein target | everything else |
| Daily Summary | A Date, D Calories Burned, F Steps | B, C, E, G to P |
| Daily Log | A Date, C Meal, D Food Item, E Servings, K Notes | B, F to J |
| Food Database | A Food Item, B Serving Size, C Calories, D Protein, E Carbs, F Fat, G Fiber, H Source | none |

Nutrition in Food Database is always for one serving. Daily Log multiplies it by Servings.

## Rules for every write

1. Read the tab first. Write to the first row where column A is empty. Do not use an "append row" action, because some sheets have formulas filled far down the tab. If the row has no formulas, add them from `references/new-sheet.md`.
2. Never overwrite a formula cell.
3. Write dates as real dates (YYYY-MM-DD), not text. Use the user's local date. If they say "yesterday", work it out.
4. Meal is one of Breakfast, Lunch, Dinner or Snack.
5. The Food Item in Daily Log must match the Food Database name exactly.
6. Each date has one row in Daily Summary. If the date is there, update that row. If not, add it.
7. After writing, read the rows back. If Calories says "Not in database", fix the name.
8. If you cannot edit the sheet, say so and give the rows to paste. Never say something was saved when it was not.

## Photo of a nutrition label

1. Read the serving size, calories, protein, carbs, fat and fiber. Check whether the numbers are per serving or per 100 g, and convert to one serving. If energy is in kJ, divide by 4.184.
2. If a number is unreadable, ask. Do not guess a label.
3. Look for the food in Food Database. If it is missing, add it with Source "Label".
4. Log it if the user ate it. Ask how many servings if they did not say.

## Photo or description of a meal

1. List each food with an estimated portion. Use foods already in Food Database where they fit, and turn the portion into servings (150 g of a 100 g food is 1.5).
2. Add missing foods with Source "Estimate".
3. Count visible or likely oil, ghee, sauces and sugary drinks. They are the usual reason a photo estimate is too low.
4. If one unknown would change the total a lot, ask one short question. Otherwise log it and state the assumption in Notes.

## Screenshot from a workout or step app

1. Read the date, calories burned and steps. Write them to Daily Summary columns D and F.
2. Column D is the TOTAL burned in the day, resting plus active. Many apps show only active or workout calories. If the screenshot is unclear, ask. If it is active only, ask for the resting figure too and add the two. Do not put active calories alone in D, because the deficit would be wrong.
3. If the day already has a number, the newer full-day figure replaces it. Do not add them together.
4. Do not log exercises, sets or weights. The workout app keeps those.

## Reply

Keep it short: what was logged, then today's calories eaten, calories left and protein left, read from the sheet. Mark estimates as estimates.

Do not suggest crash diets, very low targets or skipping meals to "fix" a day. If the user seems distressed about food or their body, or mentions bingeing, purging or barely eating, stop giving numbers and gently suggest talking to a doctor.
