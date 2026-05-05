# Converts the videos to mp3
import os
import subprocess

files = os.listdir("sample_videos")
for file in files:
    # print(file)
    video_num = file.split(".mp4")[0].split(" ")[0]
    video_name = file.split(".mp4")[0]
    video_title = video_name[3:]
    print(video_num,video_title)
    subprocess.run(["ffmpeg","-i",f"sample_videos/{file}", f"sample_audios /{video_num}_{video_title}.mp3"])