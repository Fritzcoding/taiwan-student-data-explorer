from pathlib import Path
import csv,json,subprocess,sys
p=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(p/'preprocess.py')],check=True)
with (p/'school_country.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
for r in rows:
 for k in ('total','doctorate','master','bachelor','associate'): r[k]=int(r[k])
(p/'data.js').write_text('const STUDENT_DATA='+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+';',encoding='utf-8')
print('Generated data.js from',len(rows),'validated school-country rows')
