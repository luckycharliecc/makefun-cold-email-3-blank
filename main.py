"""Cold Email Formula: reusable, at most 1000 characters.

Brief order: subject variants, personalized opener with clear
placeholders, one clear call to action, a follow-up, copy-paste
ready for any product. Construction trick in the title: three
blanks only (trigger, proof number, fifteen-minute ask), plus a
send gate with numbers so a rep knows when NOT to send. The one
worked proof example is true and uncopyable: three real dog
models at 4.5 / 3.5 / 1.75 kg, every coat shot in three sizes.
"""

import os

LINES = [
    "The 3-Blank Cold Email: 1 trigger, 1 proof number, 1 fifteen-minute ask",
    "",
    "Subjects (pick one):",
    "1. {{first_name}} - saw {{trigger}}",
    "2. {{company}} + {{result}}?",
    "3. Worth 15 minutes, {{first_name}}?",
    "",
    "Hi {{first_name}}, saw {{trigger}} at {{company}} this week - most teams then hit {{pain}}.",
    "We help {{peer}} get {{result}} in {{days}} days, without {{pain}}. One proof: {{proof_number}}.",
    "Open to 15 minutes Tuesday or Thursday? I will bring the one-page plan, no deck.",
    "- {{sender}}",
    "",
    "Follow-up, day 3 (new proof only): {{first_name}}, closing the loop: {{new_proof}}. Still worth 15 minutes, or should I send the one-pager instead?",
    "",
    "Send gate: trigger under 30 days old; proof number you can source; delete any sentence a competitor could send unchanged.",
    "Proof example: three dog models, 4.5 / 3.5 / 1.75 kg, every coat photographed in all three sizes.",
]


def get_text():
    return "\n".join(LINES)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_text())


if __name__ == "__main__":
    main()
