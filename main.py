"""BTC call emitter: one exact close, one catalyst, no hedging."""

# Spot near $49,716 after a 5% bounce; the $50k breakout is the story.
CALL = "BTC closes tomorrow at $50,850, up, as the $50,000 breakout holds and short covering drives price back toward the $51,100 intraday high."


def publish_call():
    try:
        tape = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        tape = open('output/entry.txt', 'w', encoding='utf-8')
    with tape:
        tape.write(CALL)
    print(CALL)


publish_call()
