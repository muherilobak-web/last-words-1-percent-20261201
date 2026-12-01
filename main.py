# Last words of a dying phone: at 1% battery, with the screen fading, the
# phone makes one final confession — it is taking the owner's unsent drafts
# to an ex to the grave with it, no backup, no mercy, and the owner can't stop
# it because the phone is about to die. The joke is the petty revenge of a
# loyal servant on its last breath, and the battery detail (the dimming
# screen) is what makes the farewell final.
LINE = "As the screen dims at 1%, one last confession: I'm taking all 63 unsent drafts to your ex with me — no backup, no cloud, no mercy. Bye forever."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
