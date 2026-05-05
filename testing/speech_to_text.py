import whisper
import json

model = whisper.load_model("base")

result = model.transcribe(audio= "sample_audios/01_Focus on getting better.mp3",
                          language="en",
                          task="transcribe",
                          word_timestamps= False)

# print(result['segments'])
chunks = []
for segment in result['segments']:
    chunks.append({"id":segment['id'],"start": segment['start'],"end": segment['end'],"text":segment['text']})
print(chunks)

with open("output.json","w") as f:
    json.dump(chunks,f)