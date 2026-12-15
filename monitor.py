"""Collecte automatique de liens officiels, sans générer d'affirmations politiques."""
import json, re, urllib.request, html
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
URL='https://www.vie-publique.fr/election-presidentielle'
class Links(HTMLParser):
 def __init__(self): super().__init__(); self.href=None; self.buf=[]; self.items=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a': self.href=dict(attrs).get('href');self.buf=[]
 def handle_data(self,data):
  if self.href is not None:self.buf.append(data)
 def handle_endtag(self,tag):
  if tag=='a' and self.href is not None:
   title=' '.join(''.join(self.buf).split());link=self.href
   if len(title)>25 and ('président' in title.lower() or 'candidat' in title.lower() or 'élection' in title.lower()) and link.startswith('/'):
    self.items.append({'title':title[:180],'url':'https://www.vie-publique.fr'+link,'date':datetime.now(timezone.utc).date().isoformat()})
   self.href=None
req=urllib.request.Request(URL,headers={'User-Agent':'Mozilla/5.0 (compatible; CivicMonitor/1.0)'})
try:
 with urllib.request.urlopen(req,timeout=25) as r: body=r.read().decode('utf-8','replace')
 p=Links();p.feed(body)
 path=Path(__file__).with_name('monitoring.json');old=json.loads(path.read_text()) if path.exists() else {'items':[]}
 found={x['url']:x for x in old['items']}
 for x in p.items:found.setdefault(x['url'],x)
 path.write_text(json.dumps({'updated':datetime.now(timezone.utc).isoformat(),'items':list(found.values())[-100:][::-1]},ensure_ascii=False,indent=2)+'\n')
except Exception as e:
 print('Collecte indisponible, données conservées:',e)
