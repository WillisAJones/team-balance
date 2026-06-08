
def win_pct(wins, losses):
    return wins / (wins + losses)

def classify(pct):
    if pct > 0.7:
        return "strong"
    elif pct > 0.5:
        return "winning"
    else:
        return "losing"

def main():
    teams = {"Texas": (13, 2), "Kansas": (5, 7), "Duke": (8, 5), "SMU": (12, 1)}
    for team, (wins, losses) in teams.items():
        pct = win_pct(wins, losses)
        print(f"{team}: {pct:.3f} ({classify(pct)})")

main()
