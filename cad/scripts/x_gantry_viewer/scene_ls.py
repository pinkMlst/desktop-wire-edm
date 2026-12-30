import json
d=json.load(open('project files'))
for it in d['meta']['items']:
  if it['g'] in ('cframe','wire') or it['n'].startswith(('p08','p09','p10','noz','mk8')): print(it)
print(d['meta'].keys())
for k in d['meta']:
  if k!='items': print(k, json.dumps(d['meta'][k])[:800])
