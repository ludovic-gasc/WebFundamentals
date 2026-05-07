import json

# Load HAR file
with open('AI-exam/www.belgiantrain.be.json', encoding='utf-8') as f:
    data = json.load(f)

entries = data['log']['entries']

# Filter XHR and Fetch requests
xhr_fetch = [e for e in entries if e['_resourceType'] in ['xhr', 'fetch']]

print(f'Total XHR/Fetch requests: {len(xhr_fetch)}\n')
print('='*100)

for i, e in enumerate(xhr_fetch, 1):
    method = e['request']['method']
    url = e['request']['url']
    status = e['response']['status']
    mime = e['response']['content']['mimeType']
    
    print(f'\n{i}. {method} {url}')
    print(f'   Status: {status} | Content-Type: {mime}')
    
    # Check if response has JSON content
    if 'json' in mime.lower():
        print(f'   [JSON] Response')
    
print('\n' + '='*100)
print('\nDocument requests (HTML pages):')
docs = [e for e in entries if e['_resourceType'] == 'document']
for i, e in enumerate(docs, 1):
    url = e['request']['url']
    status = e['response']['status']
    print(f'{i}. GET {url} -> {status}')

# Made with Bob
