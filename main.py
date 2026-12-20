from pathlib import Path

LINE = "I snoozed your reminder 14 times, then texted 'Happy 30th, Maya!' to your brother; he sent back a photo of you blowing out the candles without me."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
