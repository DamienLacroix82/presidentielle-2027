import json,urllib.request
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime,timezone
class Links(HTMLParser):
 def __init__(self):super().__init__();self.url=None;self.words=[];self.items=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a':self.url=dict(attrs).get('href');self.words=[]
 def handle_data(self,text):
  if self.url is not None:self.words.append(text)
 def handle_endtag(self,tag):
  if tag=='a' and self.url is not None:
   title=' '.join(''.join(self.words).split());url=self.url
   if len(title)>20 and url.startswith('/') and any(w in title.lower() for w in ('président','élection','candidat')):self.items.append({'title':title[:180],'url':'https://www.vie-publique.fr'+url})
   self.url=None
p=Path(__file__).with_name('monitoring.json');old=json.loads(p.read_text()) if p.exists() else {'items':[]}
req=urllib.request.Request('https://www.vie-publique.fr/election-presidentielle',headers={'User-Agent':'Mozilla/5.0'})
with urllib.request.urlopen(req,timeout=25) as r:body=r.read().decode('utf-8','replace')
parser=Links();parser.feed(body)
if not parser.items:raise RuntimeError('Aucun lien détecté, anciennes données conservées')
items={x['url']:x for x in old['items']}
for x in parser.items:items.setdefault(x['url'],x)
p.write_text(json.dumps({'updated':datetime.now(timezone.utc).isoformat(),'items':list(items.values())[-100:][::-1]},ensure_ascii=False,indent=2)+'\n')
