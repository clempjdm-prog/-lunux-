import random
import tkinter as tk

TAILLE = 20
LARGEUR = 400
HAUTEUR = 400

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake — Lunux")
        self.canvas = tk.Canvas(root, width=LARGEUR, height=HAUTEUR, bg="#1b263b")
        self.canvas.pack()
        self.direction = "Right"
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.food = self.nouvelle_pomme()
        self.root.bind("<Key>", self.changer_dir)
        self.boucle()

    def nouvelle_pomme(self):
        return (
            random.randrange(0, LARGEUR, TAILLE),
            random.randrange(0, HAUTEUR, TAILLE),
        )

    def changer_dir(self, event):
        opposes = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if event.keysym in opposes and opposes[event.keysym] != self.direction:
            self.direction = event.keysym

    def boucle(self):
        x, y = self.snake[0]
        if self.direction == "Up": y -= TAILLE
        elif self.direction == "Down": y += TAILLE
        elif self.direction == "Left": x -= TAILLE
        elif self.direction == "Right": x += TAILLE

        tete = (x, y)
        if x < 0 or x >= LARGEUR or y < 0 or y >= HAUTEUR or tete in self.snake:
            self.canvas.create_text(LARGEUR // 2, HAUTEUR // 2, text="Game Over", fill="white", font=("Arial", 24))
            return

        self.snake.insert(0, tete)
        if tete == self.food:
            self.food = self.nouvelle_pomme()
        else:
            self.snake.pop()

        self.canvas.delete("all")
        self.canvas.create_oval(*self.food, self.food[0] + TAILLE, self.food[1] + TAILLE, fill="red")
        for sx, sy in self.snake:
            self.canvas.create_rectangle(sx, sy, sx + TAILLE, sy + TAILLE, fill="lightgreen")
        self.root.after(120, self.boucle)

root = tk.Tk()
SnakeGame(root)
root.mainloop()
