"""PaperPilot evidence rules extracted without model or account access."""
import copy,re
from datetime import datetime
from zoneinfo import ZoneInfo
from . import catalog as c

def normalized(text):
    return ' '.join(str(text).split())

def date_in_quote(value, quote):
    """Reject a date absent from the literal supporting text (year may be in heading)."""
    day = datetime.fromisoformat(value.replace('Z', '+00:00')).date()
    text = re.sub(r'(\d)(st|nd|rd|th)\b', r'\1', quote, flags=re.I).lower()
    explicit_years = re.findall(r'\b20\d{2}\b', text)
    if explicit_years and str(day.year) not in explicit_years:
        return False
    months = ['january','february','march','april','may','june','july','august','september','october','november','december']
    month = months[day.month-1]
    m = '(?:' + month + '|' + month[:3] + ('t?' if day.month == 9 else '') + r'\.?)'
    d = str(day.day)
    if day.day > 12 and re.search(rf'(?<!\d)0?{day.month}/0?{day.day}(?!\d)', text):
        return True  # Unambiguous month/day, often written as (5/28) in CFP notices.
    return bool(re.search(r'\b' + m + r'\s+0?' + d + r'\b|\b0?' + d + r'\s+' + m + r'\b', text) or
                re.search(rf'\b{day.year}[-/.]0?{day.month}[-/.]0?{day.day}\b', text))

def time_in_quote(stamp, text):
    text = re.sub(r'\b([ap])\.\s*m\.', r'\1m', text, flags=re.I)
    clocks = set()
    for hour, minute, period in re.findall(r'(?<!\d)(\d{1,2}):(\d{2})(?::\d{2})?\s*(am|pm)?', text, re.I):
        hour = int(hour)
        if period:
            hour = hour % 12 + (12 if period.lower() == 'pm' else 0)
        clocks.add((hour, int(minute)))
    for hour, period in re.findall(r'\b(\d{1,2})\s*(am|pm)\b', text, re.I):
        clocks.add((int(hour) % 12 + (12 if period.lower() == 'pm' else 0), 0))
    if re.search(r'\bmidnight\b', text, re.I):
        clocks.add((0, 0))
    return (stamp.hour, stamp.minute) in clocks

def validated_editions(value, pages, series, today):
    if not isinstance(value, dict) or not isinstance(value.get('editions'), list) or len(value['editions']) > 4:
        raise ValueError('官网核查结构无效')
    result = []
    lookup = {p['id']: p for p in pages}
    for row in value['editions']:
        row = copy.deepcopy(row)
        proof_by_field = {}
        sources = []
        for proof in row.pop('proofs', []):
            page = lookup.get(proof.get('source'))
            quote = normalized(proof.get('quote', ''))
            if not page or len(quote) < 8 or quote not in normalized(page['text']):
                raise ValueError('官方依据未能对应原文，保留已有日期')
            proof_by_field.setdefault(proof.get('field'), []).append(quote)
            sources.append({'url': page['url'], 'field': proof['field'], 'quote': quote[:4000]})
        edition_proof = ' '.join(proof_by_field.get('edition', []))
        if str(row.get('year')) not in edition_proof:
            raise ValueError('缺少明确届次依据')
        aliases = {'rss':'Robotics: Science and Systems', 'mm':'ACM Multimedia',
                   'icra':'Robotics and Automation', 'iros':'Intelligent Robots and Systems',
                   'corl':'Robot Learning', 'iclr':'Learning Representations',
                   'icml':'Machine Learning', 'neurips':'Neural Information Processing Systems',
                   'eccv':'European Conference on Computer Vision',
                   'ijcai':'International Joint Conference on Artificial Intelligence'}
        names = [series['name'], series['id'], aliases.get(series['id'], series['name'])]
        if not any(re.search(r'\b'+re.escape(name)+r'\b', edition_proof, re.I) for name in names):
            raise ValueError('届次引文缺少此会议名称，不能混入其他会议或仅用导航年份')
        if row.get('entryKey') is not None or row.get('paperAudience') != 'all':
            if not proof_by_field.get('rules'):
                raise ValueError('缺少首次投稿阶段依据')
        if row.get('paperAudience') == 'invited' and row.get('entryKey') == 'paper':
            raise ValueError('获邀全文不能作为首次投稿入口')
        if row.get('entryKey') == 'abstract' and row.get('paperAudience') == 'all':
            raise ValueError('强制摘要注册与全文受众不一致')
        for key in ('abstract', 'paper', 'commitment'):
            value_date = row.get(key) or row.get(key + 'Day')
            quotes = ' '.join(proof_by_field.get(key, []))
            if value_date and not date_in_quote(value_date, quotes):
                raise ValueError('截止日期未对应官方原文')
            if row.get(key):
                timing = ' '.join(proof_by_field.get('timezone', []))
                has_zone = bool(re.search(r'AoE|Anywhere on Earth|\b(?:UTC|GMT|PST|PDT|EST|EDT|CET|CEST|HST|PT|ET)\b', timing, re.I))
                has_clock = bool(re.search(r'\d{1,2}:\d{2}|midnight|\d{1,2}\s*(?:am|pm)', timing + ' ' + quotes, re.I))
                if not has_zone or not has_clock:
                    # The day has already been checked against the literal text.
                    # Do not discard it just because the model invented precision.
                    row[key + 'Day'] = row[key][:10]
                    row[key] = None
                    continue
                stamp = datetime.fromisoformat(row[key].replace('Z', '+00:00'))
                if not time_in_quote(stamp, timing + ' ' + quotes):
                    raise ValueError('截止钟点未对应官方原文')
                if stamp.utcoffset() != stamp.astimezone(ZoneInfo(row['zone'])).utcoffset():
                    raise ValueError('日期偏移与官方时区不一致')
                if re.search(r'AoE|Anywhere on Earth', timing, re.I) and stamp.utcoffset().total_seconds() != -43200:
                    raise ValueError('AoE 必须按 UTC-12 记录')
        if (row.get('commitment') or row.get('commitmentDay')) and (row.get('submissionProcess') != 'arr' or row.get('entryKey') != 'paper'):
            raise ValueError('Commitment 仅作为 ARR 送审后的阶段')
        if row.get('abstract') and row.get('paper') and datetime.fromisoformat(row['abstract'].replace('Z','+00:00')) > datetime.fromisoformat(row['paper'].replace('Z','+00:00')):
            raise ValueError('摘要截止晚于全文截止')
        if row.get('entryKey') and not (row.get(row['entryKey']) or row.get(row['entryKey']+'Day')):
            row['entryKey'] = None
        source = next(p['url'] for p in sources if p['field'] == 'edition')
        row.update(source=source, sourceProofs=sources, checked=today,
                   verification='verified' if row.get('announcement') == 'cfp' else 'notlisted')
        c.validate({'schemaVersion':2,'revision':0,'updates':[], 'series':[{**series,'editions':[row]}]})
        result.append(row)
    return result
