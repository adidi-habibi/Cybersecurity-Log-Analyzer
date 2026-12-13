import re
from datetime import datetime, timedelta
from collections import defaultdict, deque
from ipaddress import ip_address

PATTERN = re.compile(r'^(\S+)\s+(FAIL|SUCCESS|DENIED)\s+(\S+)\s+(\S+)$')

def analyze(text):
    events, rejected = [], 0
    for line in text.splitlines():
        if not line.strip(): continue
        try:
            stamp, action, user, ip = PATTERN.fullmatch(line.strip()).groups()
            stamp = datetime.strptime(stamp, '%Y-%m-%dT%H:%M:%S')
            ip = str(ip_address(ip))
        except (AttributeError, ValueError):
            rejected += 1
            continue
        events.append(dict(time=stamp, action=action, user=user, ip=ip))
    events.sort(key=lambda e:e['time'])
    windows = defaultdict(deque)
    for e in events:
        e['severity'], e['alert'] = 'Info', 'Successful login'
        if e['action'] == 'DENIED':
            e['severity'], e['alert'] = 'Medium', 'Access denied'
        if e['action'] == 'FAIL':
            q = windows[e['ip']]
            while q and e['time']-q[0] > timedelta(minutes=5): q.popleft()
            q.append(e['time'])
            e['severity'], e['alert'] = 'Medium', 'Failed login'
            if len(q)>=5: e['severity'], e['alert'] = 'High', 'Possible brute force'
    return events, rejected
