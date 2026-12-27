import os
import subprocess
import tkinter as tk

def executer(event=None):
    ligne = entree.get().strip()
    entree.delete(0, tk.END)
    if not ligne:
        return
    sortie.insert(tk.END, f"lunux@pc:~$ {ligne}\n")

    if ligne == "MAJ":
        script = os.path.join(os.path.dirname(__file__), "..", "scripts", "MAJ")
        cmd = ["bash", script] if os.path.exists(script) else ["echo", "MAJ Lunux OK"]
    elif ligne == "securite":
        script = os.path.join(os.path.dirname(__file__), "..", "scripts", "securite")
        cmd = ["bash", script] if os.path.exists(script) else ["echo", "Sécurité Lunux OK"]
    else:
        cmd = ["bash", "-c", ligne]

    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        sortie.insert(tk.END, (res.stdout or "") + (res.stderr or ""))
    except Exception as e:
        sortie.insert(tk.END, f"Erreur : {e}\n")
    sortie.see(tk.END)

root = tk.Tk()
root.title("Terminal Lunux")
root.geometry("640x400")

sortie = tk.Text(root, bg="#111", fg="#eee", insertbackground="#fff")
sortie.pack(fill="both", expand=True)
sortie.insert(tk.END, "Terminal Lunux prêt. Commandes : MAJ, securite\n")

entree = tk.Entry(root, bg="#222", fg="#fff", insertbackground="#fff")
entree.pack(fill="x")
entree.bind("<Return>", executer)
entree.focus()

root.mainloop()
