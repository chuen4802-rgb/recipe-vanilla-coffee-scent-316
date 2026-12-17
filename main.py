from pathlib import Path

ENTRY = """Velvet Vanilla Coffee Room Scent

750 ml water; 35 g coffee beans, cracked; 1 vanilla pod (3 g), split, scraped; 12 g brown sugar; 5 g cocoa; 4 g cinnamon stick; 4 cardamom pods, crushed; 6 g orange peel (no pith); 2 cloves; 0.5 g salt.

1. Rub vanilla seeds into sugar; toast beans, cinnamon, cardamom and cloves dry on medium heat, 90 seconds, stirring.
2. Add the rest; heat to 85-90°C, never boiling, then simmer at 70-75°C for 45 minutes, topping up with hot water.
3. Rest 5 minutes; set uncovered pot in room.

Scent: espresso softened by creamy vanilla and cocoa, lifted by orange and cardamom, with caramel spice - luxurious, warm and balanced, never cloying.

Safety: room scent only - never on skin or to drink; keep the hot pot from children, pets and fabrics.
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(ENTRY)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
