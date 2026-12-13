import os


ENTRY = (
    "Home soto ayam: at the last second, pour smoking golden garlic oil "
    "over the turmeric broth so it sizzles, steams, and smells like "
    "Sunday \u2014 'just a little' becomes seconds."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
