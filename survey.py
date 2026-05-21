import tkinter as tk
import random

window = tk.Tk()
window.title("Zombie Survival")

canvas = tk.Canvas(window, width=700, height=500, bg="darkgreen")
canvas.pack()

# Player
player = canvas.create_rectangle(320, 220, 380, 280, fill="blue")

zombies = []
score = 0
game_over = False


def move(event):
    if game_over:
        return

    if event.keysym == "Up":
        canvas.move(player, 0, -20)

    elif event.keysym == "Down":
        canvas.move(player, 0, 20)

    elif event.keysym == "Left":
        canvas.move(player, -20, 0)

    elif event.keysym == "Right":
        canvas.move(player, 20, 0)


window.bind("<Key>", move)


def game_loop():
    global score, game_over

    if game_over:
        return

    # Spawn zombies
    if random.randint(1, 15) == 1:
        x = random.randint(0, 660)
        zombie = canvas.create_rectangle(x, 0, x + 40, 40, fill="red")
        zombies.append(zombie)

    # Move zombies
    for zombie in zombies[:]:
        canvas.move(zombie, 0, 5)

        z_pos = canvas.coords(zombie)
        p_pos = canvas.coords(player)

        # Collision detection
        if (
            p_pos[2] > z_pos[0]
            and p_pos[0] < z_pos[2]
            and p_pos[3] > z_pos[1]
            and p_pos[1] < z_pos[3]
        ):
            game_over = True

            canvas.create_text(
                350,
                250,
                text="GAME OVER",
                fill="white",
                font=("Arial", 40)
            )
            return

        # Remove zombies that leave screen
        if z_pos[1] > 500:
            canvas.delete(zombie)
            zombies.remove(zombie)

    score += 1
    window.title(f"Survival Score: {score}")

    # Repeat loop every 50 ms
    window.after(50, game_loop)


# Start game
game_loop()

window.mainloop()
