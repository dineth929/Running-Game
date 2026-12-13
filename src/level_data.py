"""Tasks for all 100 levels. A value of 0 means the level does not ask for that."""

TOTAL_LEVELS = 100


def _build(n: int) -> dict:
    jumps = seconds = score = 0
    if n <= 5:  # the original five levels
        jumps, seconds, score = ((15, 0, 0), (0, 90, 0), (0, 0, 2_000_000),
                                 (20, 0, 2_000_000), (0, 120, 0))[n - 1]
    else:
        p = (n - 6) / 94  # 0 at level 6, 1 at level 100
        kind = (n - 6) % 5
        if kind == 0:
            jumps = 8 + round(32 * p)
        elif kind == 1:
            seconds = 30 + 5 * round(24 * p)
        elif kind == 2:
            score = 100_000 + 50_000 * round(38 * p)
        elif kind == 3:
            score, jumps = 80_000 + 40_000 * round(35 * p), 5 + round(20 * p)
        else:
            seconds, jumps = 30 + 5 * round(18 * p), 4 + round(16 * p)
    return {"jumps": jumps, "seconds": seconds, "score": score, "speed": 6 + 0.5 * ((n - 1) // 20)}


LEVELS = {n: _build(n) for n in range(1, TOTAL_LEVELS + 1)}


def _clock(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


def _short(points: int) -> str:
    return f"{points / 1e6:.1f}M" if points >= 1_000_000 else f"{points // 1000}k"


def tip(n: int) -> str:
    """One simple sentence that says what to do."""
    goal = LEVELS[n]
    jumps, seconds, score = goal["jumps"], goal["seconds"], goal["score"]
    if score:
        return f"Get {score:,} points" + (f" and jump {jumps} fires!" if jumps else "!")
    if seconds:
        return f"Run for {_clock(seconds)}" + (f" and jump {jumps} fires!" if jumps else " without falling!")
    return f"Jump over {jumps} fires!"


def progress(n: int, jumps: int, elapsed: float, score: int) -> tuple[str, str, float, bool]:
    """Return the HUD title, progress text, fraction done and whether the level is won."""
    goal = LEVELS[n]
    names, texts, parts = [], [], []
    for key, have, name, show in (("score", score, "Score", _short), ("seconds", int(elapsed), "Time", _clock),
                                  ("jumps", jumps, "Jumps", str)):
        need = goal[key]
        if need:
            done = min(int(have), need)
            names.append(name)
            texts.append(f"{show(done)}/{show(need)}")
            parts.append(done / need)
    title = " + ".join(names) if len(names) > 1 else {"Score": "Reach Score", "Time": "Survive",
                                                      "Jumps": "Jump Fires"}[names[0]]
    text = "  ".join(texts) if len(texts) == 1 else texts[-1] if len(title) > 12 else "  ".join(texts)
    return title, text, sum(parts) / len(parts), all(part >= 1 for part in parts)
