#!/usr/bin/env python3
"""Build a single .apkg from all Formulas::*.txt files."""

import glob
import hashlib
import genanki

MODEL = genanki.Model(
    1607392319,
    "Math Formula",
    fields=[{"name": "Front"}, {"name": "Back"}],
    templates=[
        {
            "name": "Card 1",
            "qfmt": "{{Front}}",
            "afmt": '{{FrontSide}}<hr id="answer">{{Back}}',
        }
    ],
    css=".card { font-family: arial; font-size: 20px; text-align: center; }",
)


def stable_id(name):
    return int(hashlib.md5(name.encode()).hexdigest()[:8], 16)


def main():
    decks = {}

    for path in sorted(glob.glob("Formulas::*.txt")):
        deck_name = path.removesuffix(".txt")
        deck = genanki.Deck(stable_id(deck_name), deck_name)

        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or "\t" not in line:
                    continue
                parts = line.split("\t")
                if len(parts) < 3:
                    continue
                front, back, card_id = parts[0], parts[1], parts[2]
                note = genanki.Note(model=MODEL, fields=[front, back])
                note.guid = genanki.guid_for(card_id)
                deck.add_note(note)

        decks[deck_name] = deck
        print(f"  {deck_name}: {len(deck.notes)} cards")

    package = genanki.Package(list(decks.values()))
    output = "Formulas.apkg"
    package.write_to_file(output)
    print(f"\nWrote {output} with {sum(len(d.notes) for d in decks.values())} total cards")


if __name__ == "__main__":
    main()
