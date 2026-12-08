import os

# Candidates drafted and scored on twist / coworker voice / freshness:
# 1. Fridge label: "I labeled my lunch 'do not eat - medical.' Now someone
#    leaves thank-you notes. I don't know if I'm feeding a coworker or
#    training one." - decent twist, but fridge theft is well-worn.
# 2. Sinking chair: "My chair sinks an inch an hour, so by 4pm I'm in a
#    meeting with the floor. HR called it a posture opportunity." - visual,
#    but the HR punchline is a familiar stock beat.
# 3. Plant rota: "We put the plant on a watering rota so no one person
#    could kill it. It died Monday - three people watered it and nobody
#    updated the sheet." - fresh, but the twist lands a little flat.
# 4. Password expiry: "IT makes me change my password every month and
#    never reuse the last twelve. Mine is now just the date I gave up,
#    with an exclamation mark." - relatable, but password jokes are crowded.
# 5. Forgotten badge (winner): guest sign-in at your own desk after three
#    years; the "who are you visiting" field earns the twist, and the
#    voice sounds like an actual coworker telling it at the coffee queue.

JOKE = (
    "Forgot my badge, so security signed me in as a guest at my own desk. "
    "Three years here and the form still asked who I was visiting - I "
    "wrote 'my deadlines,' and they waved me through like that explained "
    "everything."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
