import subprocess
import tkinter as tk
from tkinter import messagebox

CATALOGUE = {
    "VLC": "vlc",
    "GIMP": "gimp",
    "VS Code": "code",
    "Discord": "discord",
}

def installer(nom, paquet):
    try:
        subprocess.run(["echo", f"Installation de {nom} ({paquet})..."], check=True)
        messagebox.showinfo("Lux Store", f"{nom} est prêt à être installé via ton dépôt Lunux.")
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

root = tk.Tk()
root.title("Lux Store")
root.geometry("420x300")

tk.Label(root, text="Lux Store — Applications Lunux", font=("Arial", 14, "bold")).pack(pady=10)
for nom, paquet in CATALOGUE.items():
    row = tk.Frame(root)
    row.pack(fill="x", padx=20, pady=5)
    tk.Label(row, text=nom, font=("Arial", 11)).pack(side="left")
    tk.Button(row, text="Installer", command=lambda n=nom, p=paquet: installer(n, p)).pack(side="right")

root.mainloop()
