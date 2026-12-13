# העברת שיחות מאמני המסחר (קוני 197) לפייפדרייב.
# להריץ בסביבת העבודה של composio: exec(הקוד) ואז sync(run_composio_tool, proxy_execute, dry=False)
#
# המאמן לא צריך לסמן "בוצעה". המערכת מסיקה שהשיחה התקיימה והסתיימה כש:
#   המאמן רשם משהו כלשהו בשורה (J–U). אין צורך בסיכום סגירה – הסיכום נכתב אוטומטית.
# אז: הסטטוס בעמודה H מתעדכן ל"בוצעה", ההערה נכתבת על עסקת החידוש (V), ובעמודה W נרשם "הועבר ✔".
# אם המאמן שינה את השורה אחרי ההעברה – בהרצה הבאה נשלחת הערת "עדכון" (לפי טביעה בעמודה Y).
# לכל שיחה נכתב אוטומטית "סיכום לאיש המכירות – איך לגשת" מכל מה שהמאמן רשם. הוא נכנס לראש ההערה בפייפ
# ונשמר גם בגיליון בעמודה Z. להריץ: sync(run_composio_tool, proxy_execute, invoke_llm, dry=False)
import datetime, hashlib
SID='1N72-7H3wSVaVXInUSmkf2Wh9JuXX49PdSYJdUvl3MEU'
LABELS=[(15,'רמת ניסיון'),(16,'שיטה'),(17,'תוצאות'),(18,'הקושי המרכזי'),(19,'דירוג המאמן')]
def is_done(row):
    # כל שיחה שהמאמן רשם בה משהו עוברת, גם בלי סיכום סגירה: הסיכום לאיש המכירות נכתב אוטומטית (החלטת בעל העסק, 13/12)
    return any(row[j].strip() for j in range(9,21))
PROMPT='''אתה עוזר לאיש מכירות בקהילת מסחר בשוק ההון. לפניך כל מה שמאמן מסחר רשם בשיחת היכרות עם לקוח שקנה חודש בקהילה ב-197 ש״ח.
כתוב בעברית בלבד סיכום קצר לאיש המכירות שיתקשר אליו להציע מנוי שנתי. בדיוק 5 שורות, כל אחת מתחילה ב"• ", בלי כותרות ובלי הקדמה:
• מי הוא (ניסיון, איך הוא סוחר, איפה הוא עומד) – משפט אחד
• הכאב האמיתי שלו, במילים שלו ככל האפשר
• מה מניע אותו ומה הוא רוצה להשיג
• איך לפתוח את השיחה – משפט פתיחה מוצע שמתחבר למשהו שהוא אמר
• ממה להיזהר בשיחה (התנגדות צפויה או נקודה רגישה)
אסור להבטיח או לרמוז על רווחים, תשואות או הצלחה כספית. אם המידע דל – כתוב רק מה שאפשר להסיק ואל תמציא.
המידע מהשיחה:
'''
def ai_summary(invoke_llm,hdr,row):
    facts="\n".join(f"{hdr[j]}: {row[j].strip()}" for j in list(range(9,15))+list(range(15,21)) if row[j].strip())
    txt,err=invoke_llm(PROMPT+facts)
    return (txt or '').strip() if not err else ''
def build_note(hdr,row,today,update=False,summary=''):
    title="עדכון – " if update else ""
    L=[f"📞 {title}שיחת מאמן מסחר – {row[6]} ({today:%d/%m})",""]
    if summary: L+=["🎯 סיכום לאיש המכירות – איך לגשת:",summary,"","— מה שהמאמן רשם —",""]
    for j in range(9,15):
        if row[j].strip(): L.append(f"{hdr[j]}\n← {row[j].strip()}\n")
    for j,lab in LABELS:
        if row[j].strip(): L.append(f"{lab}: {row[j].strip()}")
    if row[20].strip(): L+=["",f"👉 הערת המאמן לאיש המכירות: {row[20].strip()}"]
    return "\n".join(L)
FU_TITLE='רכש בלאק 197 - דיבר עם מנטור'
FU_DUE='2026-12-23'  # תאריך הפולואפ לכל מי שדיבר עם מנטור (החלטת בעל העסק)
def set_followup(proxy_execute, deal):
    # משימת מעקב המונית (סוג '_', בלי שעה) מקבלת את הכותרת והתאריך הקבועים. אחרת נוצרת משימה חדשה על שם בעל העסקה, לצד מה שכבר קבעו.
    r,e=proxy_execute('GET',f'/deals/{deal}/activities','pipedrive',query_params={'done':0})
    if e: return 'error'
    acts=[a for a in ((r or {}).get('data') or []) if a.get('type')=='_' and not a.get('done')]
    if any(a.get('subject')==FU_TITLE for a in acts): return 'already'
    # משימה שאיש מכירות קבע ידנית (יש לה שעה, או שלא נוצרה בפעולה המונית) – לא נוגעים בה. רק משימות המעקב ההמוניות בלי שעה מקבלות שם ותאריך חדשים.
    acts=sorted([a for a in acts if a.get('reference_type')=='bulk-actions' and not (a.get('due_time') or '').strip()],key=lambda a:a.get('due_date') or '9999')
    if acts:
        _,ee=proxy_execute('PUT',f"/activities/{acts[0]['id']}",'pipedrive',body={'subject':FU_TITLE,'due_date':FU_DUE})
        return 'error' if ee else 'renamed'
    d,_=proxy_execute('GET',f'/deals/{deal}','pipedrive')
    owner=((d or {}).get('data') or {}).get('user_id',{}).get('id')
    due=FU_DUE
    _,ee=proxy_execute('POST','/activities','pipedrive',body={'subject':FU_TITLE,'type':'_','deal_id':int(deal),'user_id':owner,'due_date':due})
    return 'error' if ee else 'created'
def sync(run_composio_tool, proxy_execute, invoke_llm=None, dry=True, only_test=False, force=False):
    r,e=run_composio_tool('GOOGLESHEETS_BATCH_GET',{'spreadsheet_id':SID,'ranges':["'שיחות'!A1:Z200"]})
    if e: return {'error':e}
    rows=r['data']['valueRanges'][0]['values']
    hdr=rows[0]+['']*26; out={'sent':[],'updated':[],'not_ready':[],'no_deal':[],'errors':[]}
    today=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=2)
    for i,row in enumerate(rows[2:],start=3):
        row=row+['']*(26-len(row))
        if not row[1].strip(): continue
        if only_test and row[5]!='בדיקה': continue
        if not is_done(row):
            if any(row[j].strip() for j in range(9,21)): out['not_ready'].append(row[1])
            continue
        h=hashlib.md5("|".join(row[9:21]).encode()).hexdigest()[:10]
        sent=row[22].startswith('הועבר')
        if sent and row[24]==h and not force: continue
        deal=str(row[21]).strip()
        if not deal.isdigit(): out['no_deal'].append(row[1]); continue
        summary=ai_summary(invoke_llm,hdr,row) if invoke_llm else ''
        note=build_note(hdr,row,today,update=sent,summary=summary)
        key='updated' if sent else 'sent'
        if dry: out[key].append([row[1],deal,note]); continue
        rr,ee=proxy_execute('POST','/notes','pipedrive',body={'deal_id':int(deal),'content':note.replace("\n","<br>")})
        if ee: out['errors'].append([row[1],str(ee)[:200]]); continue
        run_composio_tool('GOOGLESHEETS_UPDATE_VALUES_BATCH',{'spreadsheet_id':SID,'valueInputOption':'RAW','data':[
            {'range':f"'שיחות'!H{i}",'values':[['בוצעה']]},
            {'range':f"'שיחות'!W{i}",'values':[['הועבר ✔']]},
            {'range':f"'שיחות'!Y{i}",'values':[[h]]},
            {'range':f"'שיחות'!Z{i}",'values':[[summary]]}]})
        fu=set_followup(proxy_execute,deal) if not sent else ''
        out[key].append([row[1],deal,fu])
    return out
