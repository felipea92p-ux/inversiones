import json,urllib.request,gzip
UA={'User-Agent':'IndependentResearch research-client@example.org','Accept-Encoding':'gzip'}
def get(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60); d=r.read()
    return gzip.decompress(d) if r.headers.get('Content-Encoding')=='gzip' else d
s=json.loads(get('https://data.sec.gov/submissions/CIK0001477333.json'))
open('submissions.json','wb').write(json.dumps(s).encode())
f=s['filings']['recent']
for i in range(len(f['form'])):
    if f['filingDate'][i]>='2024-12-01' and f['form'][i] in ('10-K','10-Q','8-K','DEF 14A','S-8','424B5','424B2','8-K/A','10-K/A','SC 13G','4')[:9]:
        print(f['filingDate'][i],f['form'][i],f['accessionNumber'][i],f['primaryDocument'][i],f['items'][i] if 'items' in f else '')
open('cf.json','wb').write(get('https://data.sec.gov/api/xbrl/companyfacts/CIK0001477333.json'))
print('ok')
