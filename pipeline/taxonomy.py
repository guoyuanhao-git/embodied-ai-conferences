"""Research scope metadata is independent of submission dates and directory grades."""
from urllib.parse import urlsplit

def validate_taxonomy(catalog,taxonomy):
    if taxonomy.get('schemaVersion')!=1 or set(taxonomy.get('domains',{}))!={'embodied','foundation'}:
        raise ValueError('Invalid research domains')
    for domain in taxonomy['domains'].values():
        if not domain.get('categories') or not set(domain['categories'])<=set(taxonomy['categories']):raise ValueError('Unknown domain category')
    for s in catalog['series']:
        for field,lookup in [('researchDomains','domains'),('categories','categories'),('topicTags','topics')]:
            values=s.get(field)
            if not isinstance(values,list) or not values or len(values)!=len(set(values)) or not set(values)<=set(taxonomy[lookup]):raise ValueError('Invalid conference research classification')
        for d in s['researchDomains']:
            if not set(s['categories'])&set(taxonomy['domains'][d]['categories']):raise ValueError('Domain has no matching category')
        allowed=set().union(*(set(taxonomy['domains'][d]['categories']) for d in s['researchDomains']))
        if not set(s['categories'])<=allowed:raise ValueError('Category outside conference domains')
        review=s.get('taxonomyReview',{})
        if not review.get('checked') or not review.get('sources'):raise ValueError('Missing scope review')
        if any(urlsplit(u).scheme!='https' for u in review['sources']):raise ValueError('Invalid scope source')
    return taxonomy
