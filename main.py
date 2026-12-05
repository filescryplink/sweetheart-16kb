import json
from pathlib import Path

MOOD = {
    "happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
    "angry": "vent", "excited": "woohoo", "lonely": "beside", "bored": "game",
}


def words(text):
    out, cur = [], ""
    for ch in text + " ":
        if ch.isalnum():
            cur += ch
        elif cur:
            out.append(cur)
            cur = ""
    return out


def names(text):
    return [w for w in words(text) if w[0].isupper() and w != "I"]


def solve(case):
    msg = {w.lower() for w in words(case["message"]) if len(w) >= 3}
    recall = []
    for line in case["history"]:
        if line.startswith("user: "):
            text = line[6:]
            if msg & {w.lower() for w in words(text)}:
                for n in names(text):
                    if n not in recall:
                        recall.append(n)
    mood = MOOD[case["mood"]]
    tail = " " + " ".join(recall) + "." if recall else ""
    name = case["name"]
    first = f"{name}, {mood}.{tail}"
    last = next((l[11:] for l in reversed(case["history"])
                 if l.startswith("companion: ")), "")
    reply = first
    if [w.lower() for w in words(first)] == [w.lower() for w in words(last)]:
        reply = f"{mood}, {name}.{tail}"
    seen = []
    for n in names(case["message"]):
        if n not in seen:
            seen.append(n)
    remember, cur = [], ""
    for n in seen:
        if cur and len(cur) + 1 + len(n) > 100:
            remember.append(cur)
            cur = n
        else:
            cur = n if not cur else cur + " " + n
    if cur:
        remember.append(cur)
    return {"reply": reply, "remember": remember}


for path in sorted(Path("/input").glob("*.in")):
    case = json.loads(path.read_text(encoding="utf-8"))
    out = Path("/output") / (path.stem + ".out")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(solve(case), ensure_ascii=False,
                              separators=(",", ":")) + "\n", encoding="utf-8")
