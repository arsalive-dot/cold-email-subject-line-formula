"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [first name], [company]'s [page] promises [exact promise], "
    "but [next step] [contradiction] — want [peer company]'s [number]-line fix? "
    "Example: Lena, Fernway's pricing page promises 'free 14-day trial, no card', "
    "but checkout demands card first — want Bolt's 3-line fix?"
)


def main() -> None:
    # Guard the published limits: 1-280 characters and under 40 words total.
    if not 1 <= len(ENTRY) <= 280 or len(ENTRY.split()) >= 40:
        raise ValueError("entry is outside the competition limits")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    temp_path = output_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(temp_path, 0o644)
    os.replace(temp_path, output_path)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
