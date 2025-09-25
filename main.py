#Imports
import os
import PySimpleGUI as sg
import shutil
import zipfile
import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import filedialog
import patoolib

class Mod:
    def __init__(self, name, enabled):
        self.name = name
        self.enabled = enabled

pathFile = "path.txt"

gamePath = ""
validPath = False

baseDir = os.path.dirname(os.path.abspath(__file__))
modsFolder = os.path.join(baseDir, "mods")

mods = []

def Setup():
    if os.path.exists(pathFile):
        with open(pathFile, "r") as f:
            lines = f.read().splitlines()
            if len(lines) >= 1:
                gamePath = lines[0]
            if len(lines) >= 2:
                validPath = lines[1].strip().lower() == "true"

    while not validPath:
        newPath = filedialog.askopenfilename(
            title="Select your game executable",
            filetypes=(("Executable files", "*.exe"), ("All files", "*.*"))
        )
        currExe = os.path.basename(newPath)

        if currExe == "SonicRacingCrossWorlds.exe":
            gamePath = os.path.dirname(newPath)
            validPath = True

            # Save config (path + boolean)
            with open(pathFile, "w") as f:
                f.write(gamePath + "\n")
                f.write("True\n")
        else:
            print("Invalid path, try again")

def ChooseFile():
    pathToFile = filedialog.askopenfilename(
        title="Select a file",
        filetypes=(("Unreal PAK", "*.pak"), ("ZIP files", "*.zip"), ("RAR files", "*.rar")),
    )
    if pathToFile:
        selected_file_var.set(pathToFile)  # Update the label with the selected file path

def ImportMod(modPathVar, modNameVar):
    modPath = modPathVar.get()
    modName = modNameVar.get()

    if modPath:
        _, ext = os.path.splitext(modPath)
        ext = ext.lower()

        modFolder = os.path.join(modsFolder, modName)
        os.makedirs(modFolder, exist_ok=True)

        newMod = Mod(modName, True)
        mods.append(newMod)

        if ext == ".pak":
            newModPath = os.path.join(modFolder, modName + ext)
            shutil.copy(modPath, newModPath)
            print("Copied PAK to:", newModPath)

        elif ext in (".zip", ".rar"):
            patoolib.extract_archive(modPath, outdir=modFolder)
            print(f"Extracted {ext.upper()} to:", modFolder)




root = Tk()
root.title("Sonic Cross Mod Manager")
root.geometry("500x400")

mod_name_var = StringVar()
selected_file_var = StringVar(value="No file selected")
mod_name_var = tk.StringVar()

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

mod_list_frame = ttk.Frame(notebook)
notebook.add(mod_list_frame, text="Mods")

import_frame = ttk.Frame(notebook)
notebook.add(import_frame, text="Import Mod")

tree = ttk.Treeview(mod_list_frame, columns=("Mod Name", "Enabled"), show="headings", height=10)
tree.heading("Mod Name", text="Mod Name")
tree.heading("Enabled", text="Enabled")
tree.column("Enabled", width=80)
tree.pack(fill="both", expand=True, padx=10, pady=10)

for mod in mods:
    tree.insert("", END, text=mod.name, values=(mod.enabled))

# Create a frame inside import_frame for layout
file_select_frame = ttk.Frame(import_frame)
file_select_frame.pack(pady=20, padx=10, fill="x")

# Button in column 0
import_button = tk.Button(file_select_frame, text="Choose Mod File", command=ChooseFile)
import_button.grid(row=0, column=0, sticky="w")  # Align left

# Label in column 1
importedModPath = tk.Label(file_select_frame, textvariable=selected_file_var, wraplength=300, justify="left")
importedModPath.grid(row=0, column=1, sticky="w", padx=10)

nameSelectEntry = ttk.Frame(import_frame)
nameSelectEntry.pack(fill="x")

mod_name_label = ttk.Label(nameSelectEntry, text="Mod Name:")
mod_name_label.grid(row=0, column=0, sticky="w") # Label above Entry

modNameEntry = tk.Entry(nameSelectEntry, textvariable=mod_name_var, width=30)
modNameEntry.grid(row=0, column=1, sticky="w")  # Entry below Label

importButton = ttk.Button(import_frame, text="Import Mod File", command=lambda : ImportMod(selected_file_var, mod_name_var))
importButton.pack(fill="x", padx=10, pady=10, anchor="center")

root.mainloop()

    # while (input != "x"):
    #     userInput = input("What would you like to do?")
    #
    #     match userInput:
    #         case "1":
    #             ImportMod()


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
