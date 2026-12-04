# העברת שיחות מאמני המסחר (קוני 197) לפייפדרייב.
# להריץ בסביבת העבודה של composio: exec(הקוד) ואז sync(run_composio_tool, proxy_execute, dry=False)
#
# המאמן לא צריך לסמן "בוצעה". המערכת מסיקה שהשיחה התקיימה והסתיימה כש:
#   1. יש תשובה בלפחות 3 מתוך 6 השאלות (עמודות J–O), וגם
#   2. מולא לפחות שדה סיכום אחד מסוף השיחה (P–T מהרשימות או U – שורה לאיש המכירות).
# אז: הסטטוס בעמודה H מתעדכן ל"בוצעה", ההערה נכתבת על עסקת החידוש (V), ובעמודה W נרשם "הועבר ✔".
# אם המאמן שינה את השורה אחרי ההעברה – בהרצה הבאה נשלחת הערת "עדכון" (לפי טביעה בעמודה Y).
import datetime, hashlib
SID='1N72-7H3wSVaVXInUSmkf2Wh9JuXX49PdSYJdUvl3MEU'
LABELS=[(15,'רמת ניסיון'),(16,'שיטה'),(17,'תוצאות'),(18,'הקושי המרכזי'),(19,'דירוג המאמן')]
def is_done(row):
    answers=sum(1 for j in range(9,15) if row[j].strip())
    closing=any(row[j].strip() for j in range(15,21))
    return answers>=3 and closing
def build_note(hdr,row,today,update=False):
    title="עדכון – " if update else ""
    L=[f"📞 {title}שיחת מאמן מסחר – {row[6]} ({today:%d/%m})",""]
    for j in range(9,15):
        if row[j].strip(): L.append(f"{hdr[j]}\n← {row[j].strip()}\n")
    for j,lab in LABELS:
        if row[j].strip(): L.append(f"{lab}: {row[j].strip()}")
    if row[20].strip(): L+=["",f"👉 לאיש המכירות: {row[20].strip()}"]
    return "\n".join(L)
def sync(run_composio_tool, proxy_execute, dry=True, only_test=False):
    r,e=run_composio_tool('GOOGLESHEETS_BATCH_GET',{'spreadsheet_id':SID,'ranges':["'שיחות'!A1:Y200"]})
    if e: return {'error':e}
    rows=r['data']['valueRanges'][0]['values']
    hdr=rows[0]+['']*25; out={'sent':[],'updated':[],'not_ready':[],'no_deal':[],'errors':[]}
    today=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=2)
    for i,row in enumerate(rows[2:],start=3):
        row=row+['']*(25-len(row))
        if not row[1].strip(): continue
        if only_test and row[5]!='בדיקה': continue
        if not is_done(row):
            if any(row[j].strip() for j in range(9,21)): out['not_ready'].append(row[1])
            continue
        h=hashlib.md5("|".join(row[9:21]).encode()).hexdigest()[:10]
        sent=row[22].startswith('הועבר')
        if sent and row[24]==h: continue
        deal=str(row[21]).strip()
        if not deal.isdigit(): out['no_deal'].append(row[1]); continue
        note=build_note(hdr,row,today,update=sent)
        key='updated' if sent else 'sent'
        if dry: out[key].append([row[1],deal,note]); continue
        rr,ee=proxy_execute('POST','/notes','pipedrive',body={'deal_id':int(deal),'content':note.replace("\n","<br>")})
        if ee: out['errors'].append([row[1],str(ee)[:200]]); continue
        run_composio_tool('GOOGLESHEETS_UPDATE_VALUES_BATCH',{'spreadsheet_id':SID,'valueInputOption':'RAW','data':[
            {'range':f"'שיחות'!H{i}",'values':[['בוצעה']]},
            {'range':f"'שיחות'!W{i}",'values':[['הועבר ✔']]},
            {'range':f"'שיחות'!Y{i}",'values':[[h]]}]})
        out[key].append([row[1],deal])
    return out
