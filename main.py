from pathlib import Path

EXCUSE = "Due at work at 8, at 7:45 I slipped the tow driver $20 to rush Gary's identical silver Honda Civic off the curb, then spotted my plate on the flatbed."


def write_entry(text: str) -> None:
    payload = text + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(EXCUSE)
    write_entry(EXCUSE)


if __name__ == "__main__":
    main()
