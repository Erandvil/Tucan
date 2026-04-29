import threading
import tkinter as tk
from tkinter import filedialog, StringVar
from tkinter.ttk import Radiobutton

import yt_dlp

window = {
    "title" : "Tucan",
    "width" : 600,
    "height" : 400,
    "resizable" : True,
    "icon-path" : 'resources/icon.png'
}

def download_thread():
    global yt_link, dir_path, file_format
    selected_ext = file_format.get()
    yt_link = yt_path_entry.get()
    dir_path = dir_path_entry.get()
    print(yt_link)
    print(dir_path)

    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': f'{dir_path}/%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'progress_hooks': [progress_hook]
    }

    if selected_ext == "mp3":
        ydl_opts = {
            'format' : "bestaudio/best",
            'outtmpl': f'{dir_path}/%(title)s.%(ext)s',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'progress_hooks': [progress_hook]
        }

    elif selected_ext == "mp4":
        ydl_opts = {
            'format': "bestvideo+bestaudio/best",
            'outtmpl': f'{dir_path}/%(title)s.%(ext)s',
            'merge_output_format': 'mp4',
            'progress_hooks': [progress_hook]
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([yt_link])

    download_inform_label.config(text=f"FINISHED!")


def start_download():
    thread = threading.Thread(target=download_thread, daemon=True)
    thread.start()

def get_path():
    global dir_path, dir_path_entry
    dir_path = filedialog.askdirectory()
    dir_path_entry.insert(0, dir_path)
    print(dir_path)

def progress_hook(d):
    global download_inform_label
    bytes_val = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
    total_mb = bytes_val / 1024 / 1024

    info = d.get('info_dict', {})
    current_idx = info.get('playlist_index', 1)
    total_files = info.get('n_entries', 1)


    download_inform_label.config(text=f"Downloading {total_mb}Mb, {current_idx}, {total_files}")

# User Data
yt_link = ""
dir_path = ""

# Window Configuration
root = tk.Tk()
root.title(window["title"])
img = tk.PhotoImage(file=window["icon-path"])
root.iconphoto(False, img)
root.geometry(f'{window["width"]}x{window["height"]}')
root.resizable(width = window["resizable"], height = window["resizable"])


# Label
yt_inform_label = tk.Label(text="Enter YouTube URL")
yt_inform_label.grid(row = 0, column = 0)

dir_inform_label = tk.Label(text="Enter Directory Path")
dir_inform_label.grid(row = 1, column = 0)

download_inform_label = tk.Label(text="DOWNLOAD INFO")
download_inform_label.grid(row = 3, column = 0)

# Entry
yt_path_entry = tk.Entry(fg="black", bg="white", width=20)
yt_path_entry.grid(row = 0, column = 1)

dir_path_entry = tk.Entry(fg="black", bg="white", width=20)
dir_path_entry.grid(row = 1, column = 1)

# Button
yt_download_button = tk.Button(text="Download", command=start_download)
yt_download_button.grid(row = 0, column = 2)

choose_directory_button = tk.Button(text="Choose Directory", command=get_path)
choose_directory_button.grid(row = 1, column = 2)

# Radio Button
file_format = StringVar()
mp4_rbutton = Radiobutton(text="MP4", variable=file_format, value="mp4")
mp4_rbutton.grid(row=0, column = 3)

mp3_rbutton = Radiobutton(text="MP3", variable=file_format, value="mp3")
mp3_rbutton.grid(row=1, column = 3)

# Render Loop
root.mainloop()