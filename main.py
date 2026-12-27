import os

TEXT = "I survived your ex, your sourdough era and three moves, but two weeks of your neighbour 'just misting' me like a salad finished me."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT.strip() == TEXT and "\n" not in TEXT
    assert TEXT.count(".") == 1 and TEXT.endswith(".")
    assert "http" not in TEXT and "@" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
