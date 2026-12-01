import json, re, html, time, urllib.request, os, sys
UA={'User-Agent':'IndependentResearch research-client@example.org','Accept-Encoding':'gzip, deflate'}
import gzip
def get(url, binary=False):
    req=urllib.request.Request(url, headers=UA)
    for i in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data=r.read()
                if r.headers.get('Content-Encoding')=='gzip': data=gzip.decompress(data)
                return data if binary else data.decode('utf-8','replace')
        except Exception as e:
            time.sleep(1.5*(i+1)); err=e
    print('FAILED',url,err); return None
def to_text(h):
    h=re.sub(r'(?is)<(script|style|head)[^>]*>.*?</\1>',' ',h)
    h=re.sub(r'(?is)<ix:header>.*?</ix:header>',' ',h)
    h=re.sub(r'(?i)</(td|th)>',' | ',h)
    h=re.sub(r'(?i)</(tr|p|div|li|h[1-6]|table)>|<br\s*/?>','\n',h)
    h=re.sub(r'(?s)<[^>]+>',' ',h)
    h=html.unescape(h).replace('\xa0',' ')
    h=re.sub(r'[ \t]+',' ',h); h=re.sub(r' *\n *','\n',h); h=re.sub(r'\n{3,}','\n\n',h)
    return h
FIL=[('10Q_3T26','0001477333-26-000061'),('8K_2026-11-05_3T26','0001477333-26-000060'),('8K_2026-08-13_conv','0000950103-26-012340'),
('10Q_2T26','0001477333-26-000054'),('8K_2026-08-06_2T26','0001477333-26-000053'),('8K_2026-06-30','0001477333-26-000042'),('DEF14A_2026','0001193125-26-263809'),
('10Q_1T26','0001477333-26-000038'),('8KA_2026-05-07','0001477333-26-000035'),('10KA_FY25','0001477333-26-000026'),('10K_FY25','0001477333-26-000016'),
('8K_2026-02-10_4T25','0001477333-26-000008'),('8K_2026-02-10_502','0001477333-26-000009'),('10Q_3T25','0001477333-25-000141'),('8K_2025-06-17_conv','0001104659-25-060250'),('10K_FY24','0001477333-25-000043'),('DEF14A_2025','0001477333-25-000065')]
CIK='1477333'
for name,acc in FIL:
    a=acc.replace('-','')
    idx=get(f'https://www.sec.gov/Archives/edgar/data/{CIK}/{a}/index.json'); time.sleep(0.15)
    if not idx: continue
    items=json.loads(idx)['directory']['item']
    docs=[i['name'] for i in items if i['name'].lower().endswith(('.htm','.html','.txt')) and not i['name'].startswith('R') and 'FilingSummary' not in i['name'] and not i['name'].endswith('-index.htm')]
    # skip the full submission .txt (huge) 
    docs=[d for d in docs if not re.match(r'^\d{10}-\d{2}-\d{6}\.txt$',d)]
    out=[]
    for d in docs:
        h=get(f'https://www.sec.gov/Archives/edgar/data/{CIK}/{a}/{d}'); time.sleep(0.15)
        if not h: continue
        t=to_text(h)
        out.append(f'\n\n===== DOCUMENTO: {d} (accession {acc}) =====\n\n'+t)
    txt=''.join(out)
    open(f'{name}.txt','w').write(txt)
    print(f'{name:28s} docs={len(docs):2d} chars={len(txt):>9,d}  files={docs[:6]}')
