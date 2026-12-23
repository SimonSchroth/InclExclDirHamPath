def show_progress(done, total, label="", width=30):
    percent = done * 100 // total
    # nur neu zeichnen, wenn sich die Prozentzahl ändert (spart Zeit)
    if done > 1 and percent == (done - 1) * 100 // total:
        return

    filled = width * done // total
    bar = "■" * filled + "□" * (width - filled)
    print(f"\r{label} [{bar}] {percent:3d}%", end="", flush=True)

    if done == total:
        print()
