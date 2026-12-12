import os

LINE = (
    "On payday I was too full to fold; today I'm carrying a $214 receipt "
    "for 'limited' sneakers and just enough coins to make Monday's bus "
    "fare somebody else's problem."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
