import tkinter as tk

expr = ""

def appuyer(val):
    global expr
    if val == "C":
        expr = ""
    elif val == "=":
        try:
            expr = str(eval(expr, {"__builtins__": {}}, {}))
        except Exception:
            expr = "Erreur"
    else:
        expr += val
    ecran_var.set(expr)

root = tk.Tk()
root.title("Calculatrice")
root.geometry("280x340")

ecran_var = tk.StringVar(value="")
tk.Entry(root, textvariable=ecran_var, font=("Arial", 18), justify="right").pack(fill="x", padx=8, pady=8)

touches = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"],
]
for ligne in touches:
    frame = tk.Frame(root)
    frame.pack(fill="both", expand=True)
    for t in ligne:
        tk.Button(frame, text=t, font=("Arial", 14), command=lambda v=t: appuyer(v)).pack(side="left", fill="both", expand=True)

root.mainloop()
