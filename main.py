import os

PARTS = []
PARTS.append("For privacy, every variable ")
PARTS.append("is now called data2: ")
PARTS.append("userEmail and homeAddress ")
PARTS.append("leaked personal data ")
PARTS.append("in plain sight, so ")
PARTS.append("the codebase is anonymized, ")
PARTS.append("including from me.")


def entry_text():
    return "".join(PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text):
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    text = entry_text()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()

