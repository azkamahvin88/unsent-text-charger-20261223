"""Write the single entry line to /output/entry.txt."""
import os

LINE = 'hey, you left your charger at mine back in march and i still plug it in next to my bed every night, just in case you come back for it'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
