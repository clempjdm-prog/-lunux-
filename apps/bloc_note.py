import tkinter as tk
from tkinter import filedialog

def ouvrir():
    chemin = filedialog.askopenfilename()
    if chemin:
        with open(chemin, "r", encoding="utf-8") as f:
            zone.delete("1.0", tk.END)
            zone.insert("1.0", f.read())

def sauvegarder():
    chemin = filedialog.asksaveasfilename(defaultextension=".txt")
    if chemin:
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(zone.get("1.0", tk.END))

root = tk.Tk()
root.title("Bloc-notes")
root.geometry("560x400")

barre = tk.Frame(root)
barre.pack(fill="x")
tk.Button(barre, text="Ouvrir", command=ouvrir).pack(side="left")
tk.Button(barre, text="Enregistrer", command=sauvegarder).pack(side="left")

zone = tk.Text(root, wrap="word")
zone.pack(fill="both", expand=True)

root.mainloop()
