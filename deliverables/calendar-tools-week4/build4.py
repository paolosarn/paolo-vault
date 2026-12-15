import json,icalendar,recurring_ical_events,datetime as dt,zoneinfo
U='/root/.claude/uploads/dacf3b36-3105-52ba-b322-0649b9ce4d44/'
def m(t):h,mm=map(int,t.split(':'));return h*60+mm
def f(x):return f"{x//60}:{x%60:02d}"
MEET=['call','meeting','huddle','strategy','mashup','leadership','s2s','wpe']
def load(fn,tz,days,rename):
  cal=icalendar.Calendar.from_ical(open(U+fn,'rb').read());out=[]
  for e in recurring_ical_events.of(cal).between(dt.date(2026,12,21),dt.date(2026,12,26)):
    s=e['DTSTART'].dt;en=e['DTEND'].dt
    if not isinstance(s,dt.datetime):continue
    s=s.astimezone(zoneinfo.ZoneInfo(tz));en=en.astimezone(zoneinfo.ZoneInfo(tz))
    d=s.strftime('%a')
    if d not in days:continue
    n=str(e['SUMMARY']).strip();k='xm' if any(w in n.lower() for w in MEET) else 'x'
    key=(d,s.strftime('%H:%M'),n)
    if key in rename:n=rename[key];k='ren'
    out.append([d,s.hour*60+s.minute,en.hour*60+en.minute,n,k])
  return out
def build(name,fn,tz,days,S,E,rename,fixed,peps,pepday,tasks,eng,fill=[]):
  B=load(fn,tz,days,rename);NE=len(B)
  for d,a,b,n,k in fixed:B.append([d,m(a),m(b),n,k])
  def free(d,a,b):return a>=S and b<=E and not any(x[0]==d and x[1]<b and x[2]>a for x in B)
  def place(n,dur,ds,k):
    for d in ds:
      for a in range(S,E-dur+1,15):
        if free(d,a,a+dur):B.append([d,a,a+dur,n,k]);return True
    return False
  miss=[]
  for c in peps:
    if not place(c+' Peptide Analytics',15,pepday,'pa'):miss.append(c+' Peptide Analytics')
  for n,dur,ds,k in tasks:
    if not place(n,dur,ds,k):miss.append(n)
  q=[];left={c:n-sum(1 for x in B if x[3]==c+' Engagement') for c,n in eng.items()}
  while any(v>0 for v in left.values()):
    for c in sorted(left,key=lambda c:-left[c]):
      if left[c]>0:q.append(c);left[c]-=1
  un=[];di=0
  for c in q:
    ok=False
    for j in range(len(days)):
      d=days[(di+j)%len(days)]
      for a in range(S,E-15+1,15):
        if free(d,a,a+15) and not any(x[0]==d and x[3]==c+' Engagement' and (x[2]==a or x[1]==a+15) for x in B):
          B.append([d,a,a+15,c+' Engagement','e']);ok=True;break
      if ok:di=(di+j+1)%len(days);break
    if not ok:un.append(c)
  for n,dur,ds,k in fill:
    place(n,dur,ds,k)
  ec=sum(1 for x in B if x[3].endswith(' Engagement'))
  return {'name':name,'zone':'Pacific' if 'Los' in tz else 'Eastern','S':S,'E':E,'days':days,
   'blocks':[[d,f(a),f(b),n,k,i>=NE] for i,(d,a,b,n,k) in enumerate(B)],'miss':miss,'un':un,'eng':ec}
R={}
R['Paolo']=build('Paolo','c9c6f351-paolo.sarnataro_10.ics','America/Los_Angeles',['Mon','Tue','Wed'],420,900,
 {('Tue','10:00','Dan Brown Engagement'):'Aaron Graves (Keller Williams) Engagement',('Wed','11:00','Dan Brown Engagement'):'Aaron Graves (Keller Williams) Engagement'},
 [['Mon','7:45','8:45','Optimizing New Clients | Shorties Agency','a'],
  ['Wed','11:30','11:45','Notes from the S2S','atl'],
  ['Wed','12:45','13:30','Update Spend Tracker | Check To-dos | Update Benchmarking Sheet','r'],
  ['Wed','13:45','14:15','Bible Time','xm']],
 ['Ascend','Lumineris','Middleman','Highlander','Vitas Research','PinWRX'],['Tue','Wed'],
 [('Engagement Recaps',30,['Wed'],'rc'),('Social Ads Check & Adjustments',30,['Mon'],'r'),
  ('Like & react to TAL LinkedIn posts',15,['Tue'],'r'),('Update Notes & Documents | Basecamp',15,['Mon'],'r'),('Update Notes & Documents | Basecamp',15,['Tue'],'r')],
 {'TAL Las Vegas':4,'Aaron Graves (Keller Williams)':2})
spec=lambda last,sa,two=True:[*[('Agorapulse Leads + Checks Due',15,[d],'r') for d in (['Mon','Tue','Wed','Thu'] if two else ['Mon','Tue','Wed'])],
 *[('GA4 Check',15,[d],'r') for d in ['Mon','Tue','Wed']],
 ('Engagement Recaps',60,['Thu'],'rc'),('Update Spend Tracker | Check To-dos | Update Benchmarking Sheet',30,['Thu'],'r'),
 ('Clean Desk / To Dos / Timesheet',30,['Thu'],'r'),('Bible Time',15,['Thu'],'xm'),
 ('Social Ads Check & Adjustments',sa,['Mon','Tue'],'r'),('Social Ads Check & Adjustments',sa,['Wed','Thu'],'r'),
 ('Like & react to TAL LinkedIn posts',15,['Tue'],'r'),('Update Notes & Documents | Basecamp',15,['Mon'],'r'),]+([('Update Notes & Documents | Basecamp',15,['Wed'],'r')] if two else [])
R['Maria']=build('Maria','cb8539b4-maria.moura_8.ics','America/New_York',['Mon','Tue','Wed','Thu'],540,960,{},
 [['Mon','11:30','12:00','Lunch','l'],['Tue','13:00','13:30','Lunch','l'],['Wed','12:30','13:00','Lunch','l'],['Thu','13:00','13:30','Lunch','l']],
 ['Pretty Peptides','Agape','NuPeps'],['Thu'],spec('Thu',60,False),
 {'NVHS':6,'J.B.C Fishing':5,'Pretty Peptides':5,'VIA Entertainment':5,'FabC Real Estate':3,'Planter Resource':2,'Florida Warehousing':2})
R['Khristopher']=build('Khristopher','ceb7e084-khristopher.palma_4.ics','America/New_York',['Mon','Tue','Wed','Thu'],540,960,{},
 [['Mon','12:00','13:00','Strategy Time','xm'],['Mon','13:00','13:30','Lunch','l'],['Tue','12:30','13:00','Lunch','l'],['Wed','12:30','13:00','Lunch','l'],['Thu','12:30','13:00','Lunch','l']],
 ['ProBio'],['Thu'],spec('Thu',30),
 {'TAL Franchise':4,'TAL Orlando':4,'Pottery King':3,'SKR Solar':2,'Certified Plumbing':2,'Best Popcorn':2},
 fill=[(f'Evergreen Content Curation | {c}',15,[d],'r') for d,c in zip(['Mon','Tue','Wed','Thu'],['TAL Orlando','Pottery King','Best Popcorn','SKR Solar'])]+[(f'Social Media Text Document Update | {c}',15,[d],'r') for d,c in zip(['Mon','Tue','Wed','Thu'],['TAL Franchise','Certified Plumbing','TAL Orlando','Pottery King'])])
for k,v in R.items():print(k,'missing:',v['miss'],'eng unplaced:',v['un'],'eng',v['eng'])
open('cal4/data.js','w').write('const R='+json.dumps(R))
