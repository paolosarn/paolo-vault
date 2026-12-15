import json,uuid,datetime as dt,icalendar
R=json.loads(open('cal4/data.js').read()[len('const R='):])
DAY={'Mon':21,'Tue':22,'Wed':23,'Thu':24,'Fri':25}
VTZ={'America/New_York':('EST','-0500','EDT','-0400'),'America/Los_Angeles':('PST','-0800','PDT','-0700')}
OOO={'Paolo':[('Thu','OOO | Christmas Eve'),('Fri','OOO | Christmas Day')],'Maria':[('Fri','OOO | Christmas Day')],'Khristopher':[('Fri','OOO | Christmas Day')]}
def esc(t):return t.replace('\\','\\\\').replace(',','\\,').replace(';','\\;')
for name in ['Paolo','Maria','Khristopher']:
  p=R[name];tz='America/Los_Angeles' if p['zone']=='Pacific' else 'America/New_York'
  sn,so,dn,do=VTZ[tz]
  L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//TAL Calendars//Paolo//EN','CALSCALE:GREGORIAN','METHOD:PUBLISH',
     'BEGIN:VTIMEZONE',f'TZID:{tz}','BEGIN:STANDARD','DTSTART:19701101T020000','RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU',f'TZOFFSETFROM:{do}',f'TZOFFSETTO:{so}',f'TZNAME:{sn}','END:STANDARD','BEGIN:DAYLIGHT','DTSTART:19700308T020000','RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU',f'TZOFFSETFROM:{so}',f'TZOFFSETTO:{do}',f'TZNAME:{dn}','END:DAYLIGHT','END:VTIMEZONE']
  stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ');n=0
  for d,a,b,t,k,new in sorted(p['blocks'],key=lambda x:(DAY[x[0]],int(x[1].split(':')[0])*60+int(x[1].split(':')[1]))):
    if not new or k=='ren':continue
    ha,ma=map(int,a.split(':'));hb,mb=map(int,b.split(':'))
    desc=''
    if 'Evergreen' in t or 'Text Document' in t:desc='Filler block. Note what was done in the EOD Recap.'
    elif 'Optimizing New Clients' in t:desc='Shorties Agency: new FB and IG pages. Bios, highlights, first posts, profile polish.'
    L+=['BEGIN:VEVENT',f'UID:{uuid.uuid4()}@tal-calendars',f'DTSTAMP:{stamp}',f'DTSTART;TZID={tz}:202612{DAY[d]:02d}T{ha:02d}{ma:02d}00',f'DTEND;TZID={tz}:202612{DAY[d]:02d}T{hb:02d}{mb:02d}00',f'SUMMARY:{esc(t)}']+([f'DESCRIPTION:{esc(desc)}'] if desc else [])+['END:VEVENT'];n+=1
  for d,t in OOO[name]:
    L+=['BEGIN:VEVENT',f'UID:{uuid.uuid4()}@tal-calendars',f'DTSTAMP:{stamp}',f'DTSTART;VALUE=DATE:202612{DAY[d]:02d}',f'DTEND;VALUE=DATE:202612{DAY[d]+1:02d}',f'SUMMARY:{esc(t)}','TRANSP:OPAQUE','END:VEVENT'];n+=1
  L.append('END:VCALENDAR')
  path=f'/home/user/paolo-vault/deliverables/{name}_Dec21-25_2026.ics'
  open(path,'w',newline='').write('\r\n'.join(L)+'\r\n')
  icalendar.Calendar.from_ical(open(path,'rb').read())
  print(name,n,'events')
