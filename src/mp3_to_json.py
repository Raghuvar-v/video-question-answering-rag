import whisper
import json
import os

model= whisper.load_model("base")

audios = os.listdir("data/sample_audios")

for audio in audios:
    number = audio.split("_")[0]
    title = audio.split("_")[1][:-4]
    print(number,title)
    result = model.transcribe(audio= f"data/sample_audios/{audio}",
                          language="en",
                          task="transcribe",
                          word_timestamps= False)
    chunks = []
    for segment in result['segments']:
        chunks.append({"number": number,"title":title,"id":segment['id'],"start": segment['start'],"end": segment['end'],"text":segment['text']})
    
    chunks_with_metadata = {"chunks": chunks, "text":result['text']}

    with open(f"data/jsons/{audio}.json","w")as f:
        json.dump(chunks_with_metadata,f)