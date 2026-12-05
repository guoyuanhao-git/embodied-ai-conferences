"""Only allowlisted public files enter the Pages artifact."""
import json,shutil
from pathlib import Path
from .catalog import validate
from .taxonomy import validate_taxonomy
from .acceptance import validate_acceptance
from .preferences import validate_preferences

def main():
    catalog=validate(json.loads(Path('data/catalog.json').read_text()))
    validate_taxonomy(catalog,json.loads(Path('data/taxonomy.json').read_text()))
    validate_acceptance(catalog,json.loads(Path('data/acceptance.json').read_text()),json.loads(Path('data/acceptance-coverage.json').read_text()))
    validate_preferences(catalog,json.loads(Path('data/preferences.json').read_text()),json.loads(Path('data/acceptance-coverage.json').read_text()))
    out=Path('dist');shutil.rmtree(out,ignore_errors=True);out.mkdir()
    for name in ['index.html','conference.html','research.html']:
        shutil.copyfile(name,out/name)
    for name in ['assets','data']:shutil.copytree(name,out/name)
    (out/'.nojekyll').touch()
    print('Built dist/; no publication performed')
if __name__=='__main__':main()
