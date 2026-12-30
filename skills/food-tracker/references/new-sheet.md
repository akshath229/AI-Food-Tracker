# New tracker in Google Sheets or another online spreadsheet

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
