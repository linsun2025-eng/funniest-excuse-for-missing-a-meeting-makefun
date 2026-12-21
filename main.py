from pathlib import Path

ENTRY = "I missed the meeting because my calendar invited me to 'focus time' and I took it as a legally binding alibi."

def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
