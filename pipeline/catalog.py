"""Shared schema v2 validation adapted from PaperPilot; no account dependencies."""
import re
from datetime import date, datetime
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

def validate(value, previous=None):
    if not isinstance(value, dict) or value.get('schemaVersion') != 2 or type(value.get('revision')) is not int:
        raise ValueError('请选择完整会议目录（版本 2）')
    series = value.get('series')
    if not isinstance(series, list) or not 1 <= len(series) <= 100 or not isinstance(value.get('updates'), list):
        raise ValueError('会议目录缺少会议或更新记录')
    for update in value['updates']:
        if not isinstance(update, dict) or ('checks' in update and not isinstance(update['checks'], list)):
            raise ValueError('会议更新记录格式无效')
        for check in update.get('checks', []):
            if not isinstance(check, dict) or not isinstance(check.get('id'), str):
                raise ValueError('会议核查记录格式无效')
    ids = set()
    for item in series:
        ident = item.get('id', '')
        if not re.fullmatch(r'[a-z0-9-]{1,60}', ident) or ident in ids:
            raise ValueError('会议标识无效或重复')
        ids.add(ident)
        if any(not isinstance(item.get(k), str) for k in ('name', 'rank', 'topics', 'group')):
            raise ValueError('会议资料不完整')
        if item['rank'] not in ('A', 'B', 'C', 'N'):
            raise ValueError('CCF 分类无效')
        if not isinstance(item.get('editions'), list) or not 1 <= len(item['editions']) <= 100:
            raise ValueError('缺少届次资料')
        years = set()
        for e in item['editions']:
            if type(e.get('year')) is not int or not 2000 <= e['year'] <= 2100 or e['year'] in years:
                raise ValueError('届次无效或重复')
            years.add(e['year'])
            u = urlsplit(e.get('source', ''))
            if u.scheme != 'https' or not u.hostname or u.username or u.password:
                raise ValueError('官方来源地址无效')
            proofs = e.get('sourceProofs', [])
            if not isinstance(proofs, list) or len(proofs) > 100:
                raise ValueError('官方依据格式无效')
            for proof in proofs:
                if not isinstance(proof, dict):
                    raise ValueError('官方依据格式无效')
                address = urlsplit(proof.get('url', ''))
                if address.scheme != 'https' or not address.hostname or address.username or address.password:
                    raise ValueError('官方依据地址无效')
            if e.get('announcement') not in ('cfp', 'meeting', 'unverified') or e.get('entryKey') not in (None, 'abstract', 'paper') or e.get('paperAudience') not in ('all', 'registered', 'invited'):
                raise ValueError('投稿阶段规则无效')
            if e.get('verification') not in ('verified', 'notlisted', 'failed', 'conflict') or not e.get('evidence'):
                raise ValueError('缺少核查依据')
            try:
                if e.get('checked'):
                    date.fromisoformat(e['checked'])
                elif e['announcement'] != 'unverified':
                    raise ValueError('缺少核查日期')
                ZoneInfo(e['zone'])
                if (e.get('commitment') or e.get('commitmentDay')) and (e.get('submissionProcess') != 'arr' or e.get('entryKey') != 'paper'):
                    raise ValueError('Commitment 不能作为首次投稿入口')
                for key in ('abstract', 'paper', 'commitment'):
                    if e.get(key):
                        if datetime.fromisoformat(e[key].replace('Z', '+00:00')).tzinfo is None:
                            raise ValueError('缺少时区')
                    if e.get(key + 'Day'):
                        date.fromisoformat(e[key + 'Day'])
                    if e.get(key) and e.get(key + 'Day'):
                        raise ValueError('日期重复')
                if e.get('paper') and e.get('commitment') and datetime.fromisoformat(e['commitment'].replace('Z','+00:00')) < datetime.fromisoformat(e['paper'].replace('Z','+00:00')):
                    raise ValueError('Commitment 早于 ARR 送审')
                if e.get('entryKey') and (e['announcement'] != 'cfp' or not (e.get(e['entryKey']) or e.get(e['entryKey'] + 'Day'))):
                    raise ValueError('缺少首次投稿日期')
            except (ValueError, KeyError, TypeError) as exc:
                raise ValueError('会议日期或时区无效') from exc
    if previous:
        if value['revision'] < previous['revision']:
            raise ValueError('导入版本较旧，现有目录已保留')
        if value['revision'] == previous['revision'] and value != previous:
            raise ValueError('同一修订号内容不一致，现有目录已保留')
        for old in previous['series']:
            new = next((s for s in series if s['id'] == old['id']), None)
            if not new:
                raise ValueError('不能丢失已有会议系列')
            for edition in old['editions']:
                updated = next((e for e in new['editions'] if e['year'] == edition['year']), None)
                if not updated:
                    raise ValueError('不能丢失历届记录')
                for k in ('abstract', 'paper', 'abstractDay', 'paperDay', 'commitment', 'commitmentDay'):
                    if edition.get(k) and not updated.get(k) and not (k.endswith('Day') and updated.get(k[:-3])):
                        raise ValueError('不能清空已确认日期')
    return value
