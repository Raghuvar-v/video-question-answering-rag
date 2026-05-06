import requests
import pandas as pd
import os
import json
import joblib

def create_embedding(text_list):
    r= requests.post("http://localhost:11434/api/embed",json={
        "model": "bge-m3",
        "input":text_list
    })
    embedding = r.json()['embeddings']
    return embedding

# Testing
# a=create_embedding("cat sat on the mat")
# print(a)

jsons = os.listdir("data/jsons")
my_dict=[]
chunk_id = 0

for json_file in jsons:
    with open(f"data/jsons/{json_file}")as f:
        content = json.load(f)
    print(f"Creating embeddings for {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])

    for i,chunk in enumerate(content['chunks']):
        chunk['chunk_id']=chunk_id
        chunk['embedding']=embeddings[i]
        chunk_id += 1
        my_dict.append(chunk)
# print(my_dict)

df = pd.DataFrame.from_records(my_dict)

# Saving the dataframe using Jobllib

joblib.dump(df, 'embeddings/embeddings.joblib')

