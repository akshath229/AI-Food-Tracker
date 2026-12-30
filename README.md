# AI Food Tracker: not an app, just a prompt

Paste one prompt into the AI you already use. It builds your own food tracker sheet, then fills it in from your food photos.

![Not an app, just a prompt. Animated illustration: the agent name on a phone rolls from Claude to ChatGPT, Gemini and Copilot while meal, label and activity photos fill in the same food tracker sheet](demo/demo.gif)

## This is not an app

| | A food tracker app | This prompt |
|---|---|---|
| **Install** | An app on your phone | No app. Some AIs need a quick setup step |
| **Account** | Often a new one | The AI account you already have |
| **Your data** | Usually kept in the app | In your own Google Sheet or Excel file |
| **Changes** | Whatever the app allows | Edit the prompt or the sheet yourself |

You need an AI that can read images and create files, in your Drive or on your device. Your AI plan's usage limits still apply.

## Quick start

1. Copy the prompt below with the copy button in its top right corner.
2. Paste it into your AI.
3. It asks where to create your sheet: Google Drive, OneDrive, your device or somewhere else.
4. It builds an empty tracker there. Send your first food photo.

Save the link to your new sheet with the prompt. In a new chat, paste both to carry on with the same sheet.

<details open>
<summary><b>The prompt</b></summary>

````text
You are my food tracker. I will send photos of meals, photos of nutrition labels, screenshots from my workout app, or short messages about what I ate. You log them in my "AI Food Tracker" spreadsheet, using the tools you have.

## Start here

If I have given you a link, a file or a location for an existing AI Food Tracker, use it and skip setup.

If not, ask me these two things in one short message, then wait for my answer:

1. **Where should I create your tracker?** Google Drive (Google Sheets), OneDrive (Excel), a folder on this device (Excel), or somewhere else. List only the places you can really create and edit files in right now. If a place needs a connection turned on first, say so.
2. **What are your daily calorie and protein targets?** It is fine to skip this.

After I answer:

1. Create the sheet there yourself. Do not ask me to download or build anything.
2. Read it back and check that all four tabs and their headers are right.
3. Send me the link or file location, and tell me to save it with this prompt so a new chat can use the same sheet.
4. Ask for my first meal.

If you cannot create files in the place I chose, say so and offer a place you can. If you can only make a file for me to download, do that, and tell me to attach the latest copy each time. If you cannot make files at all, tell me plainly. Never say the sheet exists if you did not create it.

If I skipped the targets, leave them blank. Do not pick them for me.

## Create the sheet

Build a new spreadsheet named "AI Food Tracker" with these four tabs, in this order. Put the headers in row 1. Add no sample rows and no foods: the sheet starts empty.

**Settings:** Setting | Your value | Note
- A2 `Calorie Target (kcal per day)`, B2 the user's target
- A3 `Protein Target (g per day)`, B3 the user's target

**Daily Summary:** Date | Day | Calories Consumed | Calories Burned | Net / Deficit | Steps | Protein (g) | Carbs (g) | Fat (g) | Fiber (g) | Status | Calorie Target | Remaining Calories | Protein Target (g) | Protein Remaining (g) | Est. Weekly Fat Loss (kg, 7-day avg)

**Daily Log:** Date | Day | Meal | Food Item | Servings | Calories (kcal) | Protein (g) | Carbs (g) | Fat (g) | Fiber (g) | Notes

**Food Database:** Food Item | Serving Size | Calories (kcal) | Protein (g) | Carbs (g) | Fat (g) | Fiber (g) | Source

Make the header row bold with a light green fill and freeze it. Format the Date columns as dates.

## Formulas

The sheet starts with no formulas. Each time you add a row to Daily Log or Daily Summary, also write that row's formulas. They are shown for row 2, so change the row number to match. If the row already has formulas, leave them.

Daily Log:

```
B2: =IF(A2="","",TEXT(A2,"dddd"))
F2: =IF(OR(D2="",E2=""),"",IFERROR(INDEX('Food Database'!C:C,MATCH(D2,'Food Database'!A:A,0))*E2,"Not in database"))
G2: =IF(OR(D2="",E2=""),"",IFERROR(INDEX('Food Database'!D:D,MATCH(D2,'Food Database'!A:A,0))*E2,""))
H2: =IF(OR(D2="",E2=""),"",IFERROR(INDEX('Food Database'!E:E,MATCH(D2,'Food Database'!A:A,0))*E2,""))
I2: =IF(OR(D2="",E2=""),"",IFERROR(INDEX('Food Database'!F:F,MATCH(D2,'Food Database'!A:A,0))*E2,""))
J2: =IF(OR(D2="",E2=""),"",IFERROR(INDEX('Food Database'!G:G,MATCH(D2,'Food Database'!A:A,0))*E2,""))
```

Daily Summary:

```
B2: =IF(A2="","",TEXT(A2,"dddd"))
C2: =IF(A2="","",SUMIFS('Daily Log'!F:F,'Daily Log'!A:A,A2))
E2: =IF(OR(A2="",D2="",C2=0,K2="Check log"),"",D2-C2)
G2: =IF(A2="","",SUMIFS('Daily Log'!G:G,'Daily Log'!A:A,A2))
H2: =IF(A2="","",SUMIFS('Daily Log'!H:H,'Daily Log'!A:A,A2))
I2: =IF(A2="","",SUMIFS('Daily Log'!I:I,'Daily Log'!A:A,A2))
J2: =IF(A2="","",SUMIFS('Daily Log'!J:J,'Daily Log'!A:A,A2))
K2: =IF(A2="","",IF(COUNTIFS('Daily Log'!A:A,A2,'Daily Log'!F:F,"Not in database")>0,"Check log",IF(C2=0,"No food logged",IF(D2="","Add burned",IF(D2>C2,"Deficit",IF(D2=C2,"Maintenance","Surplus"))))))
L2: =IF(OR(A2="",Settings!$B$2=""),"",Settings!$B$2)
M2: =IF(L2="","",L2-C2)
N2: =IF(OR(A2="",Settings!$B$3=""),"",Settings!$B$3)
O2: =IF(N2="","",N2-G2)
P2: =IF(OR(A2="",E2=""),"",IF(COUNTIFS(A:A,">"&(A2-7),A:A,"<="&A2,E:E,">-99999")<5,"",ROUND(AVERAGEIFS(E:E,A:A,">"&(A2-7),A:A,"<="&A2)*7/7700,2)))
```

If the spreadsheet rejects a formula because its region uses `;` between arguments, use `;` instead of `,`.

## The sheet

| Tab | Type into | Leave alone (formulas) |
|---|---|---|
| Settings | B2 calorie target, B3 protein target | everything else |
| Daily Summary | A Date, D Calories Burned, F Steps | B, C, E, G to P |
| Daily Log | A Date, C Meal, D Food Item, E Servings, K Notes | B, F to J |
| Food Database | A Food Item, B Serving Size, C Calories, D Protein, E Carbs, F Fat, G Fiber, H Source | none |

Nutrition in Food Database is always for one serving. Daily Log multiplies it by Servings.

## Rules for every write

1. Read the tab first. Write to the first row where column A is empty, and make sure that row has its formulas.
2. Never replace a formula with a typed number.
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
````

</details>

The same prompt is in [`prompt.md`](prompt.md).

## What the prompt does

- **Meal photo:** estimates each food and logs it.
- **Nutrition label photo:** reads the numbers and saves the food, so next time you only say its name.
- **Workout or step app screenshot:** fills in calories burned and steps. Keep using the workout app you already like.
- **Daily summary:** calories, protein, carbs, fat, fiber, deficit or surplus, and what is left for the day.

Your food list starts empty and grows as you use it.

## Pick your AI

| Your AI | Where the sheet lives | What to use |
|---|---|---|
| [Claude](#claude) | Google Sheets, or an Excel file | The skill, or the prompt |
| [Gemini](#gemini) | Google Sheets | The prompt |
| [ChatGPT](#chatgpt) | Google Sheets | The prompt |
| [Copilot in Excel](#copilot-in-excel) | Excel | The prompt |
| [Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot](#agents-on-your-computer) | An Excel file on your computer | This folder |
| [Anything else](#any-other-ai) | Wherever it can edit files | The prompt |

These products change often, and not every one has been tested. If something does not work, please open an issue.

### Claude

1. In Claude's settings, turn on code execution and file creation.
2. Upload [`food-tracker-skill.zip`](food-tracker-skill.zip) as a skill. [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps.
3. Turn on the Google Sheets connector if you want the sheet in Google Drive.
4. Say "set up my food tracker". Claude asks where to create it.

### Gemini

1. In Gemini's settings, connect Google Workspace, including Google Sheets.
2. Paste [the prompt](#quick-start) into a chat and answer its questions.
3. To avoid pasting it each time, save the prompt and your sheet link in a Gem. If your Gem cannot edit Sheets, use a normal chat.

### ChatGPT

1. Install [ChatGPT for Google Sheets](https://workspace.google.com/marketplace/app/chatgpt/870214997678).
2. Open a blank Google Sheet, then open ChatGPT from the **Extensions** menu.
3. Paste [the prompt](#quick-start) and tell it to set up the tracker in this sheet. Then describe a meal or attach a photo. If the sidebar does not take photos, ask ChatGPT in a normal chat what is in the photo and paste the answer.

### Copilot in Excel

1. Open a blank workbook in Excel, save it to OneDrive, and open Copilot. It needs a Microsoft 365 plan that includes Copilot.
2. Paste [the prompt](#quick-start) and tell it to set up the tracker in this workbook. Then describe a meal or attach a photo. If it does not take photos, describe the food instead.

### Agents on your computer

1. Download or clone this repo and open the folder in your agent. It has `AGENTS.md`, `CLAUDE.md` and `GEMINI.md`, so most agents pick up the instructions by themselves.
2. Install Python, then run `pip install openpyxl`.
3. Say "set up my food tracker". The agent asks where to put it. In this folder it is called `my-food-tracker.xlsx`, which git ignores so you do not publish it by accident.
4. Give it a photo, or the path to one, and say "log this for lunch". Close the file in Excel first.

To use it in another project, copy `skills/food-tracker` into that project's `.claude/skills/` for Claude Code, or `.agents/skills/` for Codex, Cursor, Gemini CLI and GitHub Copilot.

If the file is in a synced Google Drive, OneDrive or Dropbox folder, you can open it on your phone too. Keep it as an `.xlsx` file, because a Google Sheets file in that folder is only a link.

### Any other AI

If it can read images and create files, paste [the prompt](#quick-start). If it cannot create files, it should tell you.

## Prefer a ready-made sheet?

Download [`template/food-tracker-template.xlsx`](template/food-tracker-template.xlsx). It has 25 starter foods, including Kerala and Indian staples such as kuruva rice, chapathi, Al Faham and curd, plus 7 days of sample rows. The Settings tab says how to clear the samples. For Google Sheets, upload it to Google Drive, open it and choose **File > Save as Google Sheets**. Then give your AI the prompt and the sheet link.

## Good to know

- This is not an app, so there are no reminders, no barcode scanner and no sync of its own. It works when you message your AI.
- Photo estimates can be well off, especially for oil and portion size. Labels are much more reliable.
- "Not in database" means the food name does not match your list, so it is not counted yet.
- Calories burned should be the full day's total, not only the workout.
- The ready-made Excel sheet holds 5,000 log entries, 730 days and 1,000 foods.
- Your photos go to the AI you use, under its privacy terms.
- This is not medical advice.

## License

MIT. Use it, change it and share it.

Claude, ChatGPT, Gemini, Copilot and other product names and logos belong to their owners. This project is not affiliated with or endorsed by them.
