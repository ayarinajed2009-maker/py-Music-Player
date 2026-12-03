from tkinter import * 
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from Libs.Load_Music import *
from mutagen import File
from PIL import ImageOps
#Some Configs That u Can Edit Savely I Think ! 
Size="390x580"
file=""
Tkinter_title_original="Music Player"
icon_path = "Libs/icon.png"
# Functions Before Starting Actual Code
def open_test():
    global a,file
    file = resource_path("Libs/TEST.mp3")
    print("Loaded Propebly ! ")
    open_mp3(file)
    play_music(None,0)
    Details_text="Title : "+str(get_title(None,file))+"\nArtist : "+str(get_artist(None,file))+"\nAlbum : "+str(get_album(None,file))+"\nCopyright : "+str(get_copyright(None,file))
    title.config(text=Details_text,font=("consolas",14),justify="left",anchor="w")
    a=True
def load_song_cover(song_path):
    global Label_image
    cover_img = get_album_art(song_path, size=(150, 150))
    if cover_img:
        Label_image.config(image=cover_img, text="")
        Label_image.image = cover_img
    else:
        Label_image.config(image="", text="No Cover Found")
def pause():
    global state,pause_unpause
    if state:
        state=False
        pause_unpause.config(text="pause")
        Music_Unpause(None)
    elif not(state):
        state=True
        pause_unpause.config(text="unpause")
        Music_pause(None)
def open_file_btn():
    global file,title,Tkinter_title,a
    file=""
    file_path = filedialog.askopenfilename(
        title="Select a Music File",
        filetypes=(
            ("Audio Files", "*.mp3 *.wav *.ogg *.flac"),
            ("MP3 Files", "*.mp3"),
            ("WAV Files", "*.wav"),
            ("All Files", "*.*"),
        ),
    )
    if file_path:
        file=file_path
        print("Loaded Propebly ! ")
        open_mp3(file)
        play_music(None,0)
        Details_text="Title : "+str(get_title(None,file))+"\nArtist : "+str(get_artist(None,file))+"\nAlbum : "+str(get_album(None,file))+"\nCopyright : "+str(get_copyright(None,file))
        title.config(text=Details_text,font=("consolas",14),justify="left",anchor="w")
        a=True
def Update_Title(titles:str,root):
    root.title(titles)
def update_cover(file):
    global Default_cover_art,art
    art = get_album_art(file)

    if art is not None:
        Label_image.config(image=art)
        Label_image.image = art  
    else:
        Label_image.config(image=Default_cover_art)
        Label_image.image = Default_cover_art

def update():
    global Tkinter_title,file,a,root,Tkinter_title1,art,progress_bar
    update_progress(get_lengths(file),progress_bar,time_label)
    if a:
        Tkinter_title="Playing Now "+get_title(None,file)
        Label_image.config(image=get_album_art(file))
        art=None
        update_cover(file)
        Update_Title(Tkinter_title,root)
    elif not(a):
        Details_text="Title : Unloaded\nArtist : Unloaded\nAlbum : Unloaded\nCopyright : Unloaded"
        title.config(text=Details_text)
        art=None
        Label_image.config(image=Default_cover_art)
        Label_image.image = Default_cover_art
        time_label.config(text="00:00 / 00:00")
        progress_bar["value"] = 0
        Tkinter_title=Tkinter_title1
        Update_Title(Tkinter_title,root)
    root.after(1,update)
    option_add = music_level.get()
    settings(None,option_add)
    music_level_tell.config(text=int(option_add))
 
def Stops():
    global file,a,art
    a=False
    art=None
    Close_mp3()
# Actual Code
inits()
Tkinter_title1=Tkinter_title_original
Tkinter_title=Tkinter_title1
a=False
root=tk.Tk()
#I Wasnt Know that Tkinter Can Do Like Themes !
root.option_add("*Button.borderWidth", 0)
root.option_add("*Button.highlightThickness", 0)
root.configure(bg="black")
root.option_add("*Background", "black")
root.option_add("*Foreground", "white")
root.option_add("*Button.activeBackground", "#222222")
root.option_add("*Button.activeForeground", "white")
#ttk Has It's Custom Theme Not Like Others With Option add
style = ttk.Style()
style.theme_use("clam")  # Allows custom colors on Linux
style.configure(
    "TScale", background="black", troughcolor="#333333", bordercolor="black"
)
root.title("Music Player ! ")
root.geometry(Size)
root.resizable(False, False) 
state=False
icon_img = ImageTk.PhotoImage(Image.open(resource_path(icon_path)))
root.iconphoto(False,icon_img)
test_button = tk.Button(
    text="test File",
    command=open_test
)
open_file = tk.Button(
    text="Open File",
    command=open_file_btn
)
close_file=tk.Button(
    text="Stop Music",
    command=Stops
)
pause_unpause=tk.Button(
    text="Pause",
    command=pause
)
Details_text="Title : Unloaded\nArtist : Unloaded\nAlbum : Unloaded\nCopyright : Unloaded"
title=tk.Label(
    text=Details_text,font=("consolas",14),justify="left",anchor="w",wraplength=380
)
Default_cover_art = tk.PhotoImage(file=resource_path("Libs/default_cover.png"))
Label_image = tk.Label(
    text="No Song Opened",image=Default_cover_art
)
Label_image.image = Default_cover_art
#For Some Reason It Wont Work IF I USE NORMAL TK.TTK
# WHY?????
progress_bar = ttk.Progressbar(
    root, orient="horizontal", length=350, mode="determinate", maximum=100
)
progress_bar.grid(column=0, row=4, columnspan=2, pady=15, padx=10)
#Yes I Made It So Long !
Default_sound_icon = ImageTk.PhotoImage(ImageOps.contain(Image.open(resource_path("Libs/default_sound.png")), (40, 45)))
music_icon = tk.Label(
    text="unable To load The Image",image=Default_sound_icon
)
music_level_tell = tk.Label(text="UNABLE TO UPDATE",font=("consolas",10),justify="left",anchor="w",wraplength=380)
music_level = ttk.Scale(
    root, orient="horizontal", length=150,  to=100,from_=0,value=100
)
time_label = tk.Label(root, text="00:00 / 00:00")
time_label.grid(column=0, row=5, columnspan=2)
music_level.grid(column=1,row=6,columnspan=1,padx=10,pady=15)
music_icon.grid(column=0,row=6)
music_level_tell.grid(column=0,row=7,columnspan=2)
test_button.grid(column=1,row=0,sticky="e",padx=5,pady=5)
open_file.grid(column=0, row=0, sticky="w", padx=5, pady=5)
Label_image.grid(column=0, row=1, columnspan=2, pady=10)
title.grid(column=0, row=2, columnspan=2, sticky="w", padx=5, pady=5)
close_file.grid(column=0, row=3, sticky="w", padx=5, pady=5)
pause_unpause.grid(column=1, row=3, sticky="w", padx=5, pady=5)

update()
root.mainloop()