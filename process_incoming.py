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
top_results = 5
max_index = similarities.argsort()[::-1][0:top_results]
# print(max_index)
new_df = df.loc[max_index]
# print(new_df[['number','title','text']])

prompt = f"""
You are a video retrieval assistant. You are given subtitle chunks from multiple videos.

Each chunk contains:
- video number
- video title
- start timestamp
- end timestamp
- subtitle text

DATA:
{new_df[['number','title','start','end','text']].to_json()}

-----------------------------

USER QUERY:
"{incoming_query}"

INSTRUCTIONS:
1. Find the most relevant subtitle chunks that answer the user’s query.
2. Only use the provided data. Do NOT make up information.
3. If multiple videos are relevant, return the top matches (max 3).
4. For each match, include:
   - video number
   - video title
   - start timestamp
   - end timestamp
   - short explanation of why it matches

5. If the query is unrelated to the video content, respond exactly with:
   "Sorry, I can only answer questions related to the provided videos."

OUTPUT FORMAT (strict JSON):
[
  {{
    "video_number": "...",
    "title": "...",
    "start": "...",
    "end": "...",
    "reason": "..."
  }}
]
"""

with open("prompt.txt",'w') as f:
    f.write(prompt)

# for index, item in new_df.iterrows():
#     print(index, item['number'], item['title'],item['start'],item['end'],item['text'])
