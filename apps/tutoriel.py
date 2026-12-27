import tkinter as tk

TEXTE = """Bienvenue dans Lunux !

1. Interface : barre des tâches en haut, fond ciel.
2. Applications : Firefox, Lux Store, Lux Fichier, Terminal, Calculatrice,
   Map, LibreOffice, Bloc-notes, Lecteur de code (HTML/CSS/JS/Python),
   Capture d'écran, Tutoriel d'utilisation et Snake.
3. Terminal :
   - MAJ : met à jour le système.
   - securite : active le pare-feu et prépare le chiffrement.
4. Extensions : installe d'autres logiciels via le web ou Lux Store.
"""

root = tk.Tk()
root.title("Tutoriel d'utilisation — Lunux")
root.geometry("520x320")
zone = tk.Text(root, wrap="word")
zone.pack(fill="both", expand=True, padx=10, pady=10)
zone.insert("1.0", TEXTE)
zone.config(state="disabled")
root.mainloop()
