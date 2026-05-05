import pandas as pd
import numpy as np
import joblib
from sklearn.metrics.pairwise import cosine_similarity
import requests

def create_embedding(text_list):
    r= requests.post("http://localhost:11434/api/embed", json={
        "model" : "bge-m3",
        "input": text_list
    })
    embedding = r.json()['embeddings']
    return embedding

df = joblib.load('embeddings.joblib')

incoming_query = input("Ask a question: ")
question_embedding = create_embedding([incoming_query])[0]

# Finding similarities between question embeddings and other embeddings
similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
# print(similarities)
top_results = 3
max_index = similarities.argsort()[::-1][0:top_results]
# print(max_index)
new_df = df.loc[max_index]
print(new_df[['number','title','text']])