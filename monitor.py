"""Daily documentary watch; never turns news into candidate promises."""
import json, urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
SOURCE='https://www.vie-publique.fr/election-presidentielle'
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.href=None;self.parts=[];self.items=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a':self.href=dict(attrs).get('href');self.parts=[]
 def handle_data(self,text):
  if self.href is not None:self.parts.append(text)
 def handle_endtag(self,tag):
  if tag=='a' and self.href is not None:
   title=' '.join(''.join(self.parts).split());href=self.href
   if len(title)>22 and href.startswith('/') and any(w in title.lower() for w in ('président','candidat','élection','parrainage')):
    self.items.append({'title':title[:200],'url':'https://www.vie-publique.fr'+href,'date':datetime.now(timezone.utc).date().isoformat()})
   self.href=None
p=Path(__file__).with_name('monitoring.json')
old=json.loads(p.read_text()) if p.exists() else {'items':[]}
try:
 req=urllib.request.Request(SOURCE,headers={'User-Agent':'Mozilla/5.0'})
 with urllib.request.urlopen(req,timeout=30) as r: html=r.read().decode('utf-8','replace')
 parser=Parser();parser.feed(html)
 if not parser.items:raise ValueError('No matching links; retaining prior data')
 items={x['url']:x for x in old['items']}
 for x in parser.items:items.setdefault(x['url'],x)
 result={'updated':datetime.now(timezone.utc).isoformat(),'items':list(items.values())[-100:][::-1]}
 p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
except Exception as e:
 print('Watch failed, prior data retained:',e)
 raise
