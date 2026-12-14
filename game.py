from time import monotonic


def play():
    print("Velvet Count-In | The stage lights are out. Give the band its cue.")
    hits = 0
    for tempo, beats in [(60, 2), (90, 3), (80, 4), (120, 3), (100, 4)]:
        target = 60 * beats / tempo
        print(f"Count {beats} beat intervals at {tempo} BPM ({target:.2f} seconds).")
        if input("Press Enter to start counting, or q to leave > ").strip() == "q":
            return
        print("Count now. Press Enter on the cue.", flush=True)
        start = monotonic()
        input()
        offset = monotonic() - start - target
        if abs(offset) <= 0.25:
            hits += 1
            print("Together!")
        else:
            direction = "late" if offset > 0 else "early"
            print(f"{abs(offset):.2f}s {direction}.")
    print(f"Set complete: {hits}/5 cues landed.")
    if hits >= 3:
        print("The band calls you back for the encore.")


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("Curtain down.")
