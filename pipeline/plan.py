"""Select scheduled work and a short-lived, exactly two-round trial."""
import json,os,re
from datetime import datetime,timezone
from pathlib import Path
from .automation import choose_mode,budget_limits

def plan(event,schedule,mode,series,trial,now):
    if event=='push':
        expires=datetime.fromisoformat(trial['expiresAt'])
        if not trial.get('enabled',True) or now>=expires:return {'enabled':'false','mode':'disabled','series':''}
        mode='catchup' if trial.get('mode')=='catchup' else 'daily' if trial.get('mode') in ('check','full') else 'trial'
        series='' if trial.get('mode')=='full' else 'corl,cvpr'
    elif event=='schedule':mode='catchup';series=''
    else:mode=mode or 'daily'
    if mode not in ['daily','near','weekly','monthly','trial','catchup']:raise ValueError('Invalid mode')
    if mode=='trial':series='corl,cvpr'
    if series and not re.fullmatch(r'[a-z0-9,-]+',series):raise ValueError('Invalid series selector')
    full=event=='push' and trial.get('mode')=='full'
    calls,tokens=budget_limits('daily' if mode=='catchup' else mode,full)
    return {'enabled':'true','mode':mode,'series':series,'fullScan':'true' if full else 'false','maxCalls':str(calls),'maxTokens':str(tokens)}

def main():
    trial=json.loads(Path('config/automation-trial.json').read_text())
    result=plan(os.getenv('EVENT'),os.getenv('SCHEDULE'),os.getenv('INPUT_MODE'),os.getenv('INPUT_SERIES',''),trial,datetime.now(timezone.utc))
    if result['enabled']=='true' and result['mode']=='catchup':
        from .scheduler import prepare
        prepare()
    with open(os.environ['GITHUB_OUTPUT'],'a') as out:
        for k,v in result.items():out.write(f'{k}={v}\n')
    print(json.dumps(result))
if __name__=='__main__':main()
