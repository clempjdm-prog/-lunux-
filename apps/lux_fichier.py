import os
import tkinter as tk

current_dir = os.path.expanduser("~")

def rafraichir(path=None):
    global current_dir
    if path:
        current_dir = path
    listbox.delete(0, tk.END)
    lbl_path.config(text=current_dir)
    parent = os.path.dirname(current_dir)
    if parent != current_dir:
        listbox.insert(tk.END, "..")
    try:
        for item in sorted(os.listdir(current_dir)):
            full = os.path.join(current_dir, item)
            prefix = "[DIR] " if os.path.isdir(full) else "      "
            listbox.insert(tk.END, prefix + item)
    except PermissionError:
        listbox.insert(tk.END, "[Accès refusé]")

def ouvrir(event=None):
    sel = listbox.curselection()
    if not sel:
        return
    texte = listbox.get(sel[0])
    if texte == "..":
        rafraichir(os.path.dirname(current_dir))
        return
    nom = texte.replace("[DIR] ", "").strip()
    cible = os.path.join(current_dir, nom)
    if os.path.isdir(cible):
        rafraichir(cible)

root = tk.Tk()
root.title("Lux Fichier")
root.geometry("520x380")

lbl_path = tk.Label(root, text=current_dir, anchor="w")
lbl_path.pack(fill="x", padx=8, pady=6)

listbox = tk.Listbox(root)
listbox.pack(fill="both", expand=True, padx=8, pady=4)
listbox.bind("<Double-Button-1>", ouvrir)

rafraichir()
root.mainloop()
