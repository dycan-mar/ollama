from serpapi import google_search
import os
from dotenv import load_dotenv
load_dotenv()

# result = search()

api_key=os.getenv('S327fd0bdcba84f711dc11e85229a9c7beaa11976f23fbea67509ca2563ef90ea')

print(api_key)
client=serpapi.Client(api_key=api_key)
print(client)
result=client.search({
    'engine':'google_shopping',
    'q':'hape vivo',
    'google_domain':'google.co.id',
    'gl':'id'
})

print(result)