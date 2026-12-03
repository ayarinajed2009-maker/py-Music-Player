#I DIDn't Use Ai This Time to make this Compiler But I Learned From the Old one ! 
import PyInstaller.__main__
import shutil
import os

# Configs
SCRIPT_NAME = "app.py"#This is the main Code 
APP_NAME = "Music Player"
LIB_NAME="Libs"#If U Changed The Name Of Libs ! 
ICON_FILE = "icon.ico"#As I know ICONS Didn't Work in Linux it's Windows and Macos Only



####################
#      Main Code   #
####################
for folder in ["build", "dist"]:
    if os.path.exists(folder):
        shutil.rmtree(folder)


separator = os.pathsep
#I will Not Remove Icons To make it SEE Icon Automaticly With Windows
PyInstaller.__main__.run([
    SCRIPT_NAME,
    f"--name={APP_NAME}",
    "--onefile",
    "--noconsole",
    f"--icon={ICON_FILE}",
    "--collect-all=pygame",##Why I MUST put So many of theme? If We Just able To put it IN
    "--collect-all=mutagen",#One Linge with , Seperate it
    "--collect-all=PIL",
    f"--add-data={ICON_FILE}{separator}.",
    f"--add-data={LIB_NAME}{separator}{LIB_NAME}",
    "--clean"
])

#END
print("Build complete! Your Compiled executable is Ready")
 