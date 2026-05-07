import json

# Load HAR file
with open('AI-exam/www.belgiantrain.be.json', encoding='utf-8') as f:
    data = json.load(f)

entries = data['log']['entries']

# Filter NMBS API calls (not third-party analytics)
nmbs_apis = [e for e in entries if e['_resourceType'] in ['xhr', 'fetch'] 
             and 'belgiantrain.be/api' in e['request']['url']]

print('='*100)
print('NMBS API CALLS (REST/JSON endpoints)')
print('='*100)

for i, e in enumerate(nmbs_apis, 1):
    method = e['request']['method']
    url = e['request']['url']
    status = e['response']['status']
    mime = e['response']['content']['mimeType']
    
    print(f'\n{i}. {method} {url}')
    print(f'   Status: {status}')
    print(f'   Content-Type: {mime}')
    
    # Check for POST data
    if 'postData' in e['request']:
        post_data = e['request']['postData']
        print(f'   POST Data: {post_data.get("mimeType", "N/A")}')
        if 'text' in post_data and len(post_data['text']) < 200:
            print(f'   Body: {post_data["text"][:200]}')

print('\n' + '='*100)
print('DOCUMENT REQUESTS (HTML pages with parameters)')
print('='*100)

docs = [e for e in entries if e['_resourceType'] == 'document' 
        and 'belgiantrain.be' in e['request']['url']]
for i, e in enumerate(docs, 1):
    url = e['request']['url']
    status = e['response']['status']
    # Extract query parameters
    if '?' in url:
        base_url = url.split('?')[0]
        params = url.split('?')[1] if len(url.split('?')) > 1 else ''
        print(f'\n{i}. GET {base_url}')
        print(f'   Status: {status}')
        print(f'   Parameters: {params[:150]}...')
    else:
        print(f'\n{i}. GET {url} -> {status}')

print('\n' + '='*100)
print('SUMMARY')
print('='*100)
print(f'Total NMBS API calls: {len(nmbs_apis)}')
print(f'Total HTML page loads: {len(docs)}')

# Made with Bob
