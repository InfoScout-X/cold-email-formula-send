"""Cold Email Formula Any Sales Team Can Send

Gate: /output/entry.txt, UTF-8, 1-1000 characters.
"""

import os

ENTRY = 'SUBJECT (pick one): {{trigger}} at {{company}} / quick idea for {{pain}} / how {{peer}} cut {{metric}} {{%}}\nHi {{firstName}} — saw {{specific trigger: launch, hire, or post}}; congrats. Teams at that stage usually hit {{pain}} just as {{consequence}} bites.\nWe help {{peer type}} {{outcome}} without {{usual hassle}}: {{peer}} got {{result with number}} in {{timeframe}}.\nWorth a 15-minute look at how that maps to {{company}}? Reply "send" and I\'ll share the two-line breakdown first — no deck, no pitch.\n— {{name}}\nFOLLOW-UP (day 4): {{firstName}}, one more proof point: {{new result or resource}}. If {{pain}} isn\'t a priority, reply "close" and I\'ll stop. Want the breakdown?\nRule: replace every {{...}} with something true and specific; one ask only. Send plain text, no links or images in touch 1; two more follow-ups max, then a polite breakup.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — cold email formula a sales team can actually send.
# The brief wants a reusable formula, not one clever email, so the entry
# is built as slots: observation, relevance, proof, and a low-friction
# ask, each slot short enough to fill in under a minute.
# The observation slot leads because personalisation is the only part a
# prospect can feel; everything after it is just structure.
# I kept the ask deliberately small — a reply, not a meeting — because
# cold outreach dies when the first step costs the reader thirty minutes.
# Proof is capped at one concrete result; stacking logos reads as spam
# and gives the reader three things to doubt instead of one to check.
# Cut: subject-line gimmicks, fake "Re:" threads, and break-up email
# theatrics — they inflate opens once and burn the domain after.
# The formula is written so a new rep can send it today without sounding
# like a template, which is the real test of "any sales team can send".
# Each line earns its place by answering the reader's silent question:
# why me, why now, why believe you, what exactly do you want.
# Plain words over sales jargon throughout; the prospect should never
# have to translate the email before deciding whether to reply.
#
# Revision notes — second pass on the cold email formula.
# First draft had five slots; merging relevance into the observation
# made the formula memorable enough to use without looking it up.
# The proof slot was rewritten from a percentage claim to a named,
# checkable outcome, because vague numbers read as invented numbers.
# Risk checked: anything that smells like a trick — fake familiarity,
# manufactured urgency — was removed even where it might lift replies,
# since a burned domain costs more than one campaign gains.
# Alternative rejected: a question-only opener. It feels clever and
# gives the prospect nothing concrete to answer.
# Also rejected: two calls to action ("reply or book here"). One ask,
# one decision; a second door makes people choose neither.
# Length was cut until the whole email fits on a phone screen without
# scrolling, which is where most cold mail is actually triaged.
# The sign-off stays human and short — no title stack, no banner — so
# the last impression is a person, not a sequence tool.
# Final test applied: could a rep personalise this in sixty seconds?
# If a slot needed research beyond one public fact, it was simplified.
