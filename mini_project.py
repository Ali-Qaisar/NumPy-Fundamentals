"Crystal Arena: a fictional Mobile Legends scrim powered by NumPy."
import sys
import numpy as np

HEROES = np.array(["Fredrinn", "Nana", "Layla", "Tigreal"])

def scrim(seed=42, objective_weight=3.0):
    rng = np.random.default_rng(seed)
    stats = rng.integers([0, 2, 0], [11, 16, 5], size=(HEROES.size * 3, 3))
    stats = stats.reshape(HEROES.size, 3, 3)  # hero x round x metric
    scores = (stats @ [1, 0.5, objective_weight]) * np.array([1, 1, 1.25])
    blue, red = np.split(scores, 2)
    totals = scores.sum(axis=1)
    teams = np.vstack((blue.sum(axis=0), red.sum(axis=0)))
    return stats, totals, teams, np.argsort(-totals, kind="stable")

def terminal():
    stats, totals, teams, order = scrim()
    qualified = HEROES[stats[:, :, 2].sum(axis=1) >= 6]
    print("Stat cube (hero, round, metric):", stats.shape, stats.dtype)
    print("Fredrinn in round 1 [eliminations, assists, objectives]:", stats[0, 0])
    print("Heroes with at least 6 objectives:", ", ".join(qualified) or "None")
    print("\nLeaderboard")
    for rank, i in enumerate(order, 1):
        print(f"{rank}. {HEROES[i]}: {totals[i]:.2f}")
    print("\nTeam points by round (Blue, Red):\n", teams, sep="")
    print(f"Average hero score: {totals.mean():.2f} | Std: {totals.std():.2f}")
    print("Top hero:", HEROES[order[0]])

def scoreboard():
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("Crystal Arena | NumPy Scrim")
    root.resizable(False, False)
    ink, card, white, muted = "#10182A", "#1C2940", "#F5F8FF", "#BBC9E1"
    gold, blue, red = "#F9D477", "#66D9FF", "#FF8EA1"
    board = tk.Canvas(root, width=660, height=424, bg=ink, highlightthickness=0)
    board.pack()
    controls = ttk.Frame(root, padding=(24, 12))
    controls.pack(fill="x")
    seed, weight = 42, tk.DoubleVar(value=3)

    def draw(*_):
        value = round(weight.get(), 1)
        stats, totals, teams, order = scrim(seed, value)
        board.delete("all")

        def label(x, y, text, size=11, color=white, style="normal", anchor="w"):
            board.create_text(x, y, text=text, fill=color, anchor=anchor,
                              font=("Segoe UI", size, style))

        label(24, 30, "CRYSTAL ARENA", 23, white, "bold")
        label(25, 61, f"TRAINING SCRIM  /  SEED {seed}  /  SIMULATED STATS", 10, muted)
        board.create_rectangle(24, 83, 636, 131, fill=card, outline="")
        label(38, 107, f"TOP HERO   {HEROES[order[0]]}", 15, gold, "bold")
        label(620, 107, f"{totals.max():.2f} PTS", 14, gold, "bold", "e")
        label(24, 155, "HERO LEADERBOARD", 10, muted, "bold")
        label(407, 155, "TEAM POINTS BY ROUND", 10, muted, "bold")
        for rank, i in enumerate(order, 1):
            y = 193 + (rank - 1) * 50
            color = blue if i < 2 else red
            label(24, y, f"{rank:02}", 10, color, "bold")
            label(52, y, HEROES[i], 12, white, "bold")
            label(369, y, f"{totals[i]:.2f}", 11, white, "normal", "e")
            board.create_rectangle(52, y+13, 369, y+19, fill=card, outline="")
            board.create_rectangle(52, y+13, 52+317*totals[i]/totals.max(), y+19,
                                   fill=color, outline="")
        for r, (blue_points, red_points) in enumerate(teams.T, 1):
            y = 192 + (r - 1) * 50
            label(407, y, f"R{r}", 11, muted, "bold")
            label(502, y, f"{blue_points:.2f}", 11, blue, "bold", "e")
            label(625, y, f"{red_points:.2f}", 11, red, "bold", "e")
        label(502, 334, "BLUE", 10, blue, "bold", "e")
        label(625, 334, "RED", 10, red, "bold", "e")
        qualified = ", ".join(HEROES[stats[:, :, 2].sum(axis=1) >= 6]) or "None"
        label(24, 388, f"6+ objectives: {qualified}", 10, muted)
        label(636, 388, f"Objective weight: {value:.1f}x", 10, gold, "bold", "e")

    def next_scrim():
        nonlocal seed
        seed += 1
        draw()

    ttk.Label(controls, text="Objective weight").pack(side="left")
    ttk.Scale(controls, from_=1, to=6, variable=weight, command=draw,
              length=184).pack(side="left", padx=12)
    ttk.Button(controls, text="New scrim", command=next_scrim).pack(side="right")
    draw()
    root.mainloop()

if __name__ == "__main__":
    terminal() if "--cli" in sys.argv else scoreboard()