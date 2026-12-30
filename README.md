# AI Food Tracker

Send a photo of your meal or a nutrition label to the AI you already use, and it fills in your own spreadsheet.

![Animated illustration: the agent name on a phone rolls from Claude to ChatGPT, Gemini and Copilot while meal, label and activity photos fill in the same food tracker sheet](demo/demo.gif)

There is no new app and no extra subscription. You need this sheet and an AI that can read images and edit it, in your Drive or on your device. Your AI plan's usage limits still apply.

## What it does

- **Meal photo:** estimates each food and logs it.
- **Nutrition label photo:** reads the numbers and saves the food, so next time you only say its name.
- **Workout or step app screenshot:** fills in calories burned and steps. Keep using the workout app you already like.
- **Daily summary:** calories, protein, carbs, fat, fiber, deficit or surplus, and what is left for the day.

The starter food list has 25 foods and includes Kerala and Indian staples such as kuruva rice, chapathi, Al Faham, green peas curry and curd. Your list grows as you use it.

## Set up the sheet

1. Download [`template/food-tracker-template.xlsx`](template/food-tracker-template.xlsx).
2. For Google Sheets, upload it to Google Drive, open it, and choose **File > Save as Google Sheets**.
3. In the **Settings** tab, enter your own calorie and protein targets.
4. Clear the sample rows. The Settings tab lists which columns to clear.

## Pick your AI

| Your AI | Where the sheet lives | What to use |
|---|---|---|
| [Claude](#claude) | Google Sheets, or an attached Excel file | The skill |
| [Gemini](#gemini) | Google Sheets | `prompt.md` |
| [ChatGPT](#chatgpt) | Google Sheets | `prompt.md` |
| [Copilot in Excel](#copilot-in-excel) | Excel | `prompt.md` |
| [Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot](#agents-on-your-computer) | An Excel file on your computer | This folder |
| [Anything else](#any-other-ai) | Wherever it can edit files | `prompt.md` |

These products change often, and not every one has been tested. If something does not work, please open an issue.

### Claude

1. In Claude's settings, turn on code execution and file creation.
2. Upload [`food-tracker-skill.zip`](food-tracker-skill.zip) as a skill. [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps.
3. Turn on the Google Sheets connector and paste your sheet link in the chat. Or attach the Excel file, and Claude sends back an updated copy.
4. Send a photo and say "log this for lunch".

### Gemini

1. In Gemini's settings, connect Google Workspace, including Google Sheets.
2. Copy [`prompt.md`](prompt.md) and add your sheet link where marked.
3. Paste it into a new Gem, or at the start of a chat if your Gem cannot edit Sheets.
4. Send a photo and say "log this for lunch".

### ChatGPT

1. Install [ChatGPT for Google Sheets](https://workspace.google.com/marketplace/app/chatgpt/870214997678).
2. Open your sheet, then open ChatGPT from the **Extensions** menu.
3. Paste [`prompt.md`](prompt.md), then describe the meal or attach a photo. If the sidebar does not take photos, ask ChatGPT in a normal chat what is in the photo and paste the answer.

### Copilot in Excel

1. Open the sheet in Excel and open Copilot. It needs a Microsoft 365 plan that includes Copilot.
2. Paste [`prompt.md`](prompt.md), then describe the meal or attach a photo. If it does not take photos, describe the food instead.

### Agents on your computer

1. Download or clone this repo and open the folder in your agent. It has `AGENTS.md`, `CLAUDE.md` and `GEMINI.md`, so most agents pick up the instructions by themselves.
2. Install Python, then run `pip install openpyxl`.
3. Say "set up my food tracker". The agent makes `my-food-tracker.xlsx`, which git ignores so you do not publish it by accident.
4. Give it a photo, or the path to one, and say "log this for lunch". Close the file in Excel first.

To use it in another project, copy `skills/food-tracker` into that project's `.claude/skills/` for Claude Code, or `.agents/skills/` for Codex, Cursor, Gemini CLI and GitHub Copilot.

If the file is in a synced Google Drive, OneDrive or Dropbox folder, you can open it on your phone too. Keep it as an `.xlsx` file, because a Google Sheets file in that folder is only a link.

### Any other AI

If it can read images and edit your file, paste [`prompt.md`](prompt.md) with your sheet link or file location. If it cannot edit files, it gives you the rows to paste.

## Good to know

- Photo estimates can be well off, especially for oil and portion size. Labels are much more reliable.
- "Not in database" means the food name does not match your list, so it is not counted yet.
- Calories burned should be the full day's total, not only the workout.
- The sheet holds 5,000 log entries, 730 days and 1,000 foods.
- Your photos go to the AI you use, under its privacy terms.
- This is not medical advice.

## License

MIT. Use it, change it and share it.

Claude, ChatGPT, Gemini, Copilot and other product names and logos belong to their owners. This project is not affiliated with or endorsed by them.
