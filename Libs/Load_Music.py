#NOTE:NO AI WAS USED
from pygame import mixer
from mutagen import File,MutagenError
from PIL import Image, ImageTk
from io import BytesIO
import os
import sys

#This Make The Mixer More Readable ! 
def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def inits():
    mixer.init()
def open_mp3(file:str):
    #NOTE:Not Only MP3 it can open Every Music That Mixer Music Supports
    #That Make it Support OGG, MP3, and WAV and tracker module formats like MOD and XM. 
    mixer.music.load(file)
def play_music(Must_Have_loaded_file:None,loop:int):
    mixer.music.play(loop)
def settings(Must_Have_loaded_file:None,volume:float):
    mixer.music.set_volume(volume/100)
    return mixer.music.get_volume()*100
def Music_pause(Must_Have_loaded_file:None):
    mixer.music.pause()
def Music_Unpause(Must_Have_loaded_file:None):
    mixer.music.unpause()
def Close_mp3():
    mixer.music.unload()
def Is_Still_Plays():
    return mixer.music.get_busy()
# Getting MetaData info
def get_music_metadata(Must_Have_loaded_file:None,file:str):
    try:
        return mixer.music.get_metadata(file)
    except FileNotFoundError:
        return dict(title="None",artist="None",copyright="None",album="None")
def get_title(Must_Have_loaded_file:None,file:str):
    return get_music_metadata(None,file)["title"]
def get_artist(Must_Have_loaded_file:None,file:str):
    return get_music_metadata(None,file)["artist"]
def get_copyright(Must_Have_loaded_file:None,file:str):
    return get_music_metadata(None,file)["copyright"]
def get_album(Must_Have_loaded_file:None,file:str):
    return get_music_metadata(None,file)["album"]
def get_album_art(file_path, size=(150, 150)):
    try:
        audio = File(file_path)
        artwork_data = None

        if audio is not None:
            #This for MP3 again !! 
            if hasattr(audio, "tags") and audio.tags is not None:
                for key in audio.tags.keys():
                    if key.startswith("APIC"):
                        artwork_data = audio.tags[key].data
                        break

            # For OGG files
            if (
                artwork_data is None
                and hasattr(audio, "pictures")
                and audio.pictures
            ):
                artwork_data = audio.pictures[0].data

            # 3.for MP4 files
            if (
                artwork_data is None
                and hasattr(audio, "tags")
                and "covr" in audio.tags
            ):
                artwork_data = bytes(audio.tags["covr"][0])
            
        if artwork_data:
            image = Image.open(BytesIO(artwork_data))
            image = image.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)

        return None
    except (MutagenError, FileNotFoundError, OSError):
        return ImageTk.PhotoImage(Image.open(resource_path("Libs/default_cover.png")).resize(size,Image.Resampling.LANCZOS))
def format_time(seconds):
    mins, secs = divmod(int(seconds), 60)
    return f"{mins:02d}:{secs:02d}"
def load_and_play(file_path):
    global song_length
    audio = File(file_path)
    song_length = audio.info.length if audio and audio.info else 0

    mixer.music.load(file_path)
    mixer.music.play()
    update_progress()
def update_progress(song_length,progress_bar,time_label):
    if mixer.music.get_busy() and song_length > 0:
        current_sec = mixer.music.get_pos() / 1000
        percent = (current_sec / song_length) * 100
        progress_bar["value"] = percent
        time_label.config(
            text=f"{format_time(current_sec)} / {format_time(song_length)}"
        )
def get_lengths(file:str):
    try:
        return File(file).info.length
    except (MutagenError, FileNotFoundError, OSError):
        return 0