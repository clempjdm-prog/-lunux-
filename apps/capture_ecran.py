import datetime
import subprocess
import tkinter as tk
from tkinter import messagebox

def capturer():
    nom = f"capture_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    for cmd in (["grim", nom], ["scrot", nom], ["import", "-window", "root", nom]):
        try:
            subprocess.run(cmd, check=True)
            messagebox.showinfo("Capture d'écran", f"Enregistrée : {nom}")
            return
        except Exception:
            continue
    messagebox.showwarning("Capture d'écran", "Installe grim, scrot ou ImageMagick pour enregistrer l'image.")

root = tk.Tk()
root.title("Capture d'écran")
root.geometry("300x140")
tk.Button(root, text="Prendre une capture d'écran", command=capturer).pack(expand=True)
root.mainloop()
