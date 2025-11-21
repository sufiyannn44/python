from pathlib import Path

LETTER_VALUES = {
    **dict.fromkeys(list("AJS"), 1),
    **dict.fromkeys(list("BKT"), 2),
    **dict.fromkeys(list("CLU"), 3),
    **dict.fromkeys(list("DMV"), 4),
    **dict.fromkeys(list("ENW"), 5),
    **dict.fromkeys(list("FOX"), 6),
    **dict.fromkeys(list("GPY"), 7),
    **dict.fromkeys(list("HQZ"), 8),
    **dict.fromkeys(list("IR"), 9),
}

MEANINGS = {
    1: "Independent, ambitious, leader, self-motivated.",
    2: "Cooperative, diplomatic, sensitive, peacemaker.",
    3: "Creative, expressive, social, optimistic.",
    4: "Practical, disciplined, hard-working, dependable.",
    5: "Adventurous, freedom-loving, adaptable, curious.",
    6: "Responsible, nurturing, family-oriented, protective.",
    7: "Analytical, introspective, spiritual, seeker of truth.",
    8: "Authoritative, successful in business, powerful, material.",
    9: "Compassionate, humanitarian, generous, idealistic.",
    11: "Master number — inspirational, visionary, spiritual leader.",
    22: "Master number — master builder, turns dreams into reality.",
}

def letter_value(ch: str) -> int:
    return LETTER_VALUES.get(ch.upper(), 0)

def reduce_number(n: int) -> int:
    if n in (11, 22):
        return n
    while n > 9:
        s = 0
        for d in str(n):
            s += int(d)
        if s in (11, 22):
            return s
        n = s
    return n

def name_number(name: str) -> int:
    total = 0
    for ch in name:
        total += letter_value(ch)
    return reduce_number(total)

def process_names(names):
    results = []
    summary = {}
    for raw in names:
        name = raw.strip()
        if not name:
            continue
        num = name_number(name)
        meaning = MEANINGS.get(num, "No meaning found.")
        results.append((name, num, meaning))
        summary[num] = summary.get(num, 0) + 1
    return results, summary

def format_report(results, summary):
    lines = []
    lines.append("Numerology Report")
    lines.append("=" * 40)
    for name, num, meaning in results:
        lines.append(f"Name: {name}")
        lines.append(f"Name Number: {num}")
        lines.append(f"Meaning: {meaning}")
        lines.append("-" * 40)
    lines.append("\nSummary by Number:")
    for key in sorted(summary.keys(), key=lambda x: (x not in (11,22), x)):
        lines.append(f"{key}: {summary[key]}")
    return "\n".join(lines)

def main():
    print("Enter names one per line. Enter a blank line to finish.")
    names = []
    while True:
        try:
            line = input().strip()
        except EOFError:
            break
        if line == "":
            break
        names.append(line)

    if not names:
        print("No names entered. Exiting.")
        return

    results, summary = process_names(names)
    report = format_report(results, summary)

    print("\n" + report + "\n")

    out_path = Path("numerology_report.txt")
    out_path.write_text(report, encoding="utf-8")
    print(f"Report saved to {out_path.resolve()}")

if __name__ == "__main__":
    main()
