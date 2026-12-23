import os

LINE = "I stopped between 4 and 5 because the kid in 4B has pressed every button 63 mornings straight; today he can press 'help' and wait like the rest of you."

def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE.encode("ascii")) <= 160
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
