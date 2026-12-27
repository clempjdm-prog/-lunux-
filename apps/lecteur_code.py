import subprocess
import sys
import tempfile
import tkinter as tk
from tkinter import filedialog, messagebox

def ouvrir_fichier():
    chemin = filedialog.askopenfilename(
        filetypes=[("Code", "*.html *.css *.js *.py"), ("Tous les fichiers", "*.*")]
    )
    if chemin:
        var_fichier.set(chemin)
        with open(chemin, "r", encoding="utf-8") as f:
            editeur.delete("1.0", tk.END)
            editeur.insert("1.0", f.read())

def executer_code():
    chemin = var_fichier.get().lower()
    contenu = editeur.get("1.0", tk.END)
    if chemin.endswith(".py"):
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tmp:
            tmp.write(contenu)
            tmp_path = tmp.name
        res = subprocess.run([sys.executable, tmp_path], capture_output=True, text=True)
        messagebox.showinfo("Sortie Python", (res.stdout or res.stderr or "Terminé."))
    elif chemin.endswith((".html", ".css", ".js")):
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
            if chemin.endswith(".html"):
                tmp.write(contenu)
            elif chemin.endswith(".css"):
                tmp.write(f"<style>{contenu}</style><h1>Aperçu CSS Lunux</h1>")
            else:
                tmp.write(f"<script>{contenu}</script><h1>Aperçu JS Lunux</h1>")
            tmp_path = tmp.name
        import webbrowser
        webbrowser.open("file://" + tmp_path)
    else:
        messagebox.showinfo("Lecteur de code", "Ouvre ou nomme un fichier .html, .css, .js ou .py.")

root = tk.Tk()
root.title("Lecteur de code — Lunux")
root.geometry("680x480")

var_fichier = tk.StringVar(value="nouveau.py")
barre = tk.Frame(root)
barre.pack(fill="x")
tk.Button(barre, text="Ouvrir", command=ouvrir_fichier).pack(side="left")
tk.Button(barre, text="Lire / Exécuter", command=executer_code).pack(side="left")
tk.Label(barre, textvariable=var_fichier).pack(side="left", padx=8)

editeur = tk.Text(root, bg="#1e1e1e", fg="#dcdcdc", insertbackground="#fff", font=("Consolas", 11))
editeur.pack(fill="both", expand=True)

root.mainloop()
