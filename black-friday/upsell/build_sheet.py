import csv
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

GREEN="1F7A4D"; LIGHT="E8F5EE"; GREY="F3F4F6"; YEL="FFF7D6"
thin=Side(style="thin",color="D0D5DD"); B=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical="top",horizontal="right",readingOrder=2)
center=Alignment(wrap_text=True,vertical="center",horizontal="center",readingOrder=2)

Q=[
 ("איך בינתיים ההתרשמות שלך בקהילה? למדת משהו חדש? תובנות?",
  "פתיחה רכה. לתת לו לדבר ולהקשיב. לרשום ציטוטים ותובנות במילים שלו."),
 ("האם יש לך ניסיון? אם כן, כמה ומה הניסיון?",
  "להבין כמה זמן הוא סוחר, האם סוחר לפי שיטה או מנחש ומקשיב להמלצות, האם יש לו אסטרטגיה, האם יש תוצאות עקביות או לא. חשוב שיהיה פרופיל ברור של הבנאדם: רמת הניסיון שלו ומה חסר לו."),
 ("מה הסיבה שהצטרפת לחודש בקהילה?",
  "חשוב להבין לעומק מה הסיבה. אם אומר \"רציתי לראות מה יש בפנים\" או \"רציתי לשפר את המסחר שלי\" – לרדת לעומק: מה בדיוק היית רוצה לשפר במסחר? איזה דברים חשוב לך ליישם?"),
 ("מה הסיבה לדעתך שעדיין אין לך... (כל מה שהוא אמר: תוצאות עקביות / רווחים / שיטת עבודה וכו׳)",
  "פה הוא יתחיל כנראה למכור לעצמו (לא למדתי כמו שצריך / יש לי בלאגן בראש / חוסר משמעת עצמית וכו׳). לתת לו לדבר ולרשום במילים שלו."),
 ("מה חשוב לך להפיק מהחודש בקהילה?",""),
 ("ומה המטרה שלך בתחום של שוק ההון ומסחר לשנה הקרובה?",""),
]
MENTORS=["זיו","מני","רועי","גולן","שגיא","שלו","רז","אלי","יוסף","שלמה"]
STATUS=["טרם התקשרתי","לא ענה – לנסות שוב","ביקש לחזור בשעה אחרת","בוצעה ✔","לא רלוונטי"]
EXP=["ללא ניסיון","מתחיל (עד שנה)","1–3 שנים","3+ שנים"]
METHOD=["סוחר לפי שיטה","מנחש / לפי המלצות","מעורב","לא סוחר עדיין"]
RES=["תוצאות עקביות","לא עקביות","בהפסדים","אין עדיין תוצאות"]
TEMP=["חם 🔥","פושר","קר"]

wb=Workbook()
# ---------- Tab 1: script ----------
s=wb.active; s.title="תסריט שיחה"; s.sheet_view.rightToLeft=True
s.column_dimensions["A"].width=6; s.column_dimensions["B"].width=70; s.column_dimensions["C"].width=80
s.merge_cells("A1:C1"); s["A1"]="תסריט שיחת מנטור – קוני מנוי 197 ₪ (בלאק פריידי)"
s["A1"].font=Font(bold=True,size=16,color="FFFFFF"); s["A1"].fill=PatternFill("solid",fgColor=GREEN); s["A1"].alignment=center; s.row_dimensions[1].height=34
s.merge_cells("A2:C2"); s["A2"]="מטרת השיחה: להכיר את הלקוח ולהכין אותו לאיש המכירות – לא למכור בשיחה הזו."
s["A2"].font=Font(bold=True,size=12); s["A2"].alignment=center; s.row_dimensions[2].height=24
s.merge_cells("A3:C3"); s["A3"]="⚠️ יש לשאול את השאלות בצורה זורמת תוך כדי השיחה – לא בצורה רובוטית. לרשום תשובות במילים של הלקוח בלשונית \"שיחות\"."
s["A3"].font=Font(bold=True,size=12,color="9A3412"); s["A3"].fill=PatternFill("solid",fgColor=YEL); s["A3"].alignment=center; s.row_dimensions[3].height=30
for col,t in zip("ABC",["#","השאלה","הנחיה למנטור – למה לשים לב"]):
    c=s[f"{col}5"]; c.value=t; c.font=Font(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="344054"); c.alignment=center; c.border=B
for i,(q,g) in enumerate(Q,1):
    r=5+i
    s[f"A{r}"]=i; s[f"B{r}"]=q; s[f"C{r}"]=g or "—"
    s[f"A{r}"].alignment=center; s[f"A{r}"].font=Font(bold=True,size=14,color=GREEN)
    s[f"B{r}"].font=Font(bold=True,size=12); 
    for col in "ABC":
        s[f"{col}{r}"].border=B
        if col!="A": s[f"{col}{r}"].alignment=wrap
        if i%2==0: s[f"{col}{r}"].fill=PatternFill("solid",fgColor=GREY)
    s.row_dimensions[r].height=95 if g else 40
r=5+len(Q)+2
s.merge_cells(f"A{r}:C{r}"); s[f"A{r}"]="בסיום השיחה – מלאו בלשונית \"שיחות\": רמת ניסיון, שיטה, תוצאות, דירוג (חם/פושר/קר), והערה לאיש המכירות: איך לגשת אליו ובמה לגעת."
s[f"A{r}"].font=Font(bold=True,size=11); s[f"A{r}"].fill=PatternFill("solid",fgColor=LIGHT); s[f"A{r}"].alignment=center; s.row_dimensions[r].height=36

# ---------- Tab 2: calls ----------
w=wb.create_sheet("שיחות"); w.sheet_view.rightToLeft=True
cols=[("#",5,None),("שם הלקוח",18,None),("טלפון",13,None),("תאריך רכישה",11,None),("הזמנה",9,None),("מקור",14,None),
      ("מנטור",11,None),("סטטוס שיחה",17,None)]
for i,(q,g) in enumerate(Q,1):
    cols.append((f"ש{i}. {q}",38,g))
cols+= [("רמת ניסיון",14,None),("שיטה",16,None),("תוצאות",15,None),("דירוג",10,None),
        ("👉 לאיש המכירות: איך לגשת אליו ובמה לגעת",42,None),("אימייל",24,None)]
for j,(t,wd,g) in enumerate(cols,1):
    c=w.cell(row=1,column=j,value=t); c.font=Font(bold=True,color="FFFFFF",size=11)
    c.fill=PatternFill("solid",fgColor=GREEN if t.startswith("ש") and t[1].isdigit() else "344054")
    c.alignment=center; c.border=B
    g2=w.cell(row=2,column=j,value=g if g else ("" )); g2.font=Font(italic=True,size=9,color="475467")
    g2.fill=PatternFill("solid",fgColor=YEL if g else GREY); g2.alignment=wrap; g2.border=B
    from openpyxl.utils import get_column_letter
    w.column_dimensions[get_column_letter(j)].width=wd
w.cell(row=2,column=2,value="שורה 2 = הנחיות למנטור ↓ מתחת מתחילים הלקוחות").font=Font(italic=True,size=9,color="475467")
w.row_dimensions[1].height=62; w.row_dimensions[2].height=110
rows=list(csv.reader(open("buyers.tsv",encoding="utf-8"),delimiter="\t"))
rows.sort(key=lambda x:(x[1],x[0]))
for i,(oid,d,name,phone,email,src) in enumerate(rows,1):
    r=2+i
    y,m,dd=d.split("-")
    vals=[i,name,phone,f"{int(dd)}/{int(m)}",int(oid) if oid.isdigit() else oid,src,"","טרם התקשרתי"]+[""]*6+["","","","","",email]
    for j,v in enumerate(vals,1):
        c=w.cell(row=r,column=j,value=v); c.border=B; c.alignment=wrap
        if j==3: c.number_format="@"
        if i%2==0: c.fill=PatternFill("solid",fgColor="FAFAFA")
    w.row_dimensions[r].height=60
last=2+len(rows)
w.freeze_panes="C3"
# lists sheet
L=wb.create_sheet("רשימות"); L.sheet_view.rightToLeft=True
for j,lst in enumerate([MENTORS,STATUS,EXP,METHOD,RES,TEMP],1):
    for i,v in enumerate(lst,1): L.cell(row=i,column=j,value=v)
L.sheet_state="hidden"
from openpyxl.utils import get_column_letter as GL
def dv(colidx,listcol,n):
    d=DataValidation(type="list",formula1=f"='רשימות'!${listcol}$1:${listcol}${n}",allow_blank=True)
    w.add_data_validation(d); d.add(f"{GL(colidx)}3:{GL(colidx)}{last}")
dv(7,"A",len(MENTORS)); dv(8,"B",len(STATUS))
base=8+len(Q)
dv(base+1,"C",len(EXP)); dv(base+2,"D",len(METHOD)); dv(base+3,"E",len(RES)); dv(base+4,"F",len(TEMP))
tc=GL(base+4); sc=GL(8)
w.conditional_formatting.add(f"{tc}3:{tc}{last}",FormulaRule(formula=[f'LEFT({tc}3,2)="חם"'],fill=PatternFill("solid",fgColor="FECACA")))
w.conditional_formatting.add(f"{tc}3:{tc}{last}",FormulaRule(formula=[f'{tc}3="פושר"'],fill=PatternFill("solid",fgColor="FEF08A")))
w.conditional_formatting.add(f"{tc}3:{tc}{last}",FormulaRule(formula=[f'{tc}3="קר"'],fill=PatternFill("solid",fgColor="BFDBFE")))
w.conditional_formatting.add(f"{sc}3:{sc}{last}",FormulaRule(formula=[f'LEFT({sc}3,5)="בוצעה"'],fill=PatternFill("solid",fgColor="BBF7D0")))

# ---------- Tab 3: summary ----------
S=wb.create_sheet("סיכום",1); S.sheet_view.rightToLeft=True
S.column_dimensions["A"].width=30; S.column_dimensions["B"].width=12
S["A1"]="מעקב שיחות – יום ראשון 6/12"; S["A1"].font=Font(bold=True,size=14,color=GREEN)
rng=lambda col:f"'שיחות'!{col}3:{col}{last}"
items=[("סה״כ לקוחות",f"=COUNTA({rng('B')})"),
       ("שיחות שבוצעו",f'=COUNTIF({rng(sc)},"בוצעה*")'),
       ("לא ענו",f'=COUNTIF({rng(sc)},"לא ענה*")'),
       ("טרם התקשרו",f'=COUNTIF({rng(sc)},"טרם*")'),
       ("לא שובצו למנטור",f'=COUNTBLANK({rng("G")})'),
       ("",None),("חם 🔥",f'=COUNTIF({rng(tc)},"חם*")'),("פושר",f'=COUNTIF({rng(tc)},"פושר")'),("קר",f'=COUNTIF({rng(tc)},"קר")'),
       ("",None),("שיחות לפי מנטור",None)]
r=3
for k,f in items:
    S.cell(row=r,column=1,value=k).font=Font(bold=bool(f is None and k))
    if f: S.cell(row=r,column=2,value=f).font=Font(bold=True,size=12)
    r+=1
for mname in MENTORS:
    S.cell(row=r,column=1,value=mname)
    S.cell(row=r,column=2,value=f'=COUNTIF({rng("G")},"{mname}")'); r+=1
wb.active=0
wb.save("BF197-mentor-calls.xlsx"); print("ok",last, base)
