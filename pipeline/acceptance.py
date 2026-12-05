"""Validate acceptance evidence separately from schedules and ratings."""
from urllib.parse import urlsplit

STATUSES = {'verified', 'snapshot', 'partial', 'unverified', 'reported', 'preliminary', 'conflicting'}

def has_rate(row):
    return row.get('rate') is not None or (row.get('submitted') is not None and row['submitted'] > 0 and row.get('accepted') is not None)

def validate_acceptance(catalog, data, coverage):
    ids = {s['id'] for s in catalog['series']}
    if set(data) != ids or set(coverage['editions']) != ids:
        raise ValueError('Acceptance coverage must match every catalog series')
    for sid, rows in data.items():
        years = [r['year'] for r in rows]
        expected = coverage['editions'][sid]
        if years != sorted(set(expected)) or not 1 <= len(years) <= 5:
            raise ValueError(f'{sid}: expected unique actual editions {expected}')
        for row in rows:
            if row.get('status') not in STATUSES:
                raise ValueError(f'{sid}: missing evidence status')
            for key in ['submitted', 'accepted']:
                value = row.get(key)
                if value is not None and (type(value) is not int or value < 0):
                    raise ValueError(f'{sid}: invalid {key}')
            if row.get('submitted') is not None and row.get('accepted') is not None and row['accepted'] > row['submitted']:
                raise ValueError(f'{sid}: accepted exceeds submitted')
            value = row.get('rate')
            if value is not None and (type(value) not in (int, float) or not 0 <= value <= 100):
                raise ValueError(f'{sid}: invalid rate')
            url = urlsplit(row.get('source', ''))
            if url.scheme != 'https' or not url.netloc or url.username or url.password:
                raise ValueError(f'{sid}: public HTTPS evidence required')
            if not all(row.get('track', {}).get(lang) for lang in ['zh', 'en']):
                raise ValueError(f'{sid}: bilingual statistical scope required')
            if has_rate(row) and row['status'] in {'unverified', 'partial'}:
                raise ValueError(f'{sid}: numeric rate needs an evidence status')
            if not has_rate(row) and row['status'] not in {'unverified', 'partial'}:
                raise ValueError(f'{sid}: evidence status requires a rate')
            if bool(row.get('preliminary')) != (row['status'] == 'preliminary'):
                raise ValueError(f'{sid}: preliminary result mislabeled')
    return data
