import os

SENTENCE = "Sorry you're stuck out there, but I locked myself in because that junk drawer had me spooning dead batteries and a 2019 soy-sauce packet, and I wanted privacy."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)


if __name__ == "__main__":
    main()
