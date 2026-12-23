import requests

api_key = '57eab1cee5364ef89e58fd224f6f8fb6'
url = ('https://newsapi.org/v2/everything?q='
       'tesla&from=2026-11-23&sortBy=publishedAt&apiKey='
       '57eab1cee5364ef89e58fd224f6f8fb6')

requests = requests.get(url)
content = requests.json()
#print(content)

for article in content['articles']:
    print(f'Autorul articolului: {article['author']}')
    print()
    print(f'Titlu: {article['title']}')
    print()
    print(f'Continut stire: {article['description']}')
    print('-------------------------------')
    print('-------------------------------')
    print('-------------------------------')
