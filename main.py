import os

ENTRY = (
    "Bug: smoke alarm won't stop beeping since I took its battery out "
    "to stop the beeping. It's in the trash now, beeping at the raccoons."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
