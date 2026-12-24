"""An empty desk mug texts its owner at 3 PM, begging for a refill."""

import os

TEXT = (
    "3 PM. Empty 200 minutes, I tipped into Priya's tote at 2:47; "
    "she adopted me. Refill me, reclaimed."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    assert "\n" not in TEXT
    assert "3 PM" in TEXT and "Empty" in TEXT and "Refill" in TEXT
    assert "200 minutes" in TEXT and "2:47" in TEXT and TEXT.endswith("reclaimed.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
