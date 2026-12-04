# העברת שיחות מאמני המסחר (קוני 197) לפייפדרייב.
# להריץ בסביבת העבודה של composio: exec(הקוד) ואז sync(run_composio_tool, proxy_execute, dry=False)
# שורה מועברת אם הסטטוס "בוצעה" ועמודת "הועבר לפייפ" ריקה. ההערה נכתבת על עסקת החידוש (עמודה V).
import datetime
SID='1N72-7H3wSVaVXInUSmkf2Wh9JuXX49PdSYJdUvl3MEU'
def sync(run_composio_tool, proxy_execute, dry=True, only_test=False):
    r,e=run_composio_tool('GOOGLESHEETS_BATCH_GET',{'spreadsheet_id':SID,'ranges':["'שיחות'!A1:X200"]})
    if e: return {'error':e}
    rows=r['data']['valueRanges'][0]['values']
    hdr=rows[0]; out={'sent':[],'no_deal':[],'errors':[]}
    today=datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=2)
    for i,row in enumerate(rows[2:],start=3):
        row=row+['']*(24-len(row))
        if only_test and row[5]!='בדיקה': continue
        if row[7]!='בוצעה' or row[22].startswith('הועבר'): continue
        deal=str(row[21]).strip()
        if not deal.isdigit(): out['no_deal'].append(row[1]); continue
        L=[f"📞 שיחת מאמן מסחר – {row[6]} ({today:%d/%m})",""]
        for j in range(9,15):
            if row[j].strip(): L.append(f"{hdr[j]}\n← {row[j].strip()}\n")
        for j,lab in [(15,'רמת ניסיון'),(16,'שיטה'),(17,'תוצאות'),(18,'הקושי המרכזי'),(19,'דירוג המאמן')]:
            if row[j].strip(): L.append(f"{lab}: {row[j].strip()}")
        if row[20].strip(): L+=["",f"👉 לאיש המכירות: {row[20].strip()}"]
        note="\n".join(L)
        if dry: out['sent'].append([row[1],deal,len(note)]); continue
        rr,ee=proxy_execute('POST','/notes','pipedrive',body={'deal_id':int(deal),'content':note.replace("\n","<br>")})
        if ee: out['errors'].append([row[1],str(ee)[:200]]); continue
        run_composio_tool('GOOGLESHEETS_UPDATE_VALUES_BATCH',{'spreadsheet_id':SID,'valueInputOption':'RAW','data':[{'range':f"'שיחות'!W{i}",'values':[['הועבר ✔']]}]})
        out['sent'].append([row[1],deal])
    return out
