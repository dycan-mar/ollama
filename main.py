
import streamlit as st 
from serpapi import GoogleSearch
import requests,lxml,os,json


# llm=Ollama(model="llama3.1:8b",base_url="http://127.0.0.1:11434")
st.title("Chat bot dengan llama 3")
promt = st.text_area("Masukan perintah: ")
if st.button("Generate"):
    if promt:
        with st.spinner("Generating respon"):
            params={
                "q":promt,
                "location":"Austin, Texas, United States",
                "tbm":"shop",
                "hl":"id",
                "gl":"id",
                "google_domain":"google.com",
                "api_key":"327fd0bdcba84f711dc11e85229a9c7beaa11976f23fbea67509ca2563ef90ea"
            }
            search=GoogleSearch(params)
            result=search.get_dict()

            # google_shopping=result["shopping_results"]

            # data=[]
            # i=0
            # for link in google_shopping:
            #     data.append(link["product_link"])
            st.write(result)

  
                # respon=llm.invoke(promt,stop=['<|eot_id|>'])
                
