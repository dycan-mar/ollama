from serpapi import GoogleSearch
import requests,lxml,os,json

params={
    "q":"minecraft",
    "location":"Austin, Texas, United States",
    "tbm":"shop",
    "hl":"en",
    "gl":"us",
    "google_domain":"google.com",
    "api_key":"327fd0bdcba84f711dc11e85229a9c7beaa11976f23fbea67509ca2563ef90ea"
}

search=GoogleSearch(params)
result=search.get_dict()

google_shopping=result["shopping_results"]
print(google_shopping)

# print(json.dumps(google_shopping_data, indent=2, ensure_ascii=False)) 