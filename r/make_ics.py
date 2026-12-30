"""Builds one calendar file per upcoming series part (r/<keyword>-<part>.ics) from the S list in index.html.
Run: python3 r/make_ics.py  (after adding a series or changing a date)."""
import re, json, datetime, os
here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, '..', 'index.html'), encoding='utf-8').read()
S = json.loads(re.search(r'const S=(\{.*?\});\n', s).group(1))
CH = 'https://www.youtube.com/@excelinseconds94.gaurav'
IG = 'https://www.instagram.com/excelinseconds_gaurav/'
def f(dt): return dt.strftime('%Y%m%dT%H%M%SZ')
now = datetime.datetime.now(datetime.timezone.utc)
for k, o in S.items():
    title = o['title'].split('|')[0]
    for i, p in enumerate(o['parts'], 1):
        if 'at' not in p: continue
        t = datetime.datetime.fromisoformat(p['at']).astimezone(datetime.timezone.utc)
        page = 'https://excelinseconds.digitalsathiindia.com/#' + k.replace(' ', '-')
        desc = ('Excel in Seconds par naya video aa gaya. Video dekho aur saath me practice karo.\\n'
                'YouTube: ' + CH + '\\nInstagram: ' + IG + '\\nPractice file: ' + page)
        lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Excel in Seconds//Reminder//HI', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
                 'BEGIN:VEVENT', 'UID:%s-%d-%s@excelinseconds' % (k.lower(), i, f(t)), 'DTSTAMP:' + f(now),
                 'DTSTART:' + f(t), 'DTEND:' + f(t + datetime.timedelta(minutes=15)),
                 'SUMMARY:Excel in Seconds: %s Part %d' % (title, i), 'DESCRIPTION:' + desc, 'URL:' + page,
                 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Naya Excel video 15 minute me', 'TRIGGER:-PT15M', 'END:VALARM',
                 'END:VEVENT', 'END:VCALENDAR']
        fold = lambda l: '\r\n '.join(l[j:j + 72] for j in range(0, len(l), 72))
        open(os.path.join(here, '%s-%d.ics' % (k.lower().replace(' ', '-'), i)), 'w', newline='').write('\r\n'.join(fold(l) for l in lines) + '\r\n')
        print(k, i, f(t))
