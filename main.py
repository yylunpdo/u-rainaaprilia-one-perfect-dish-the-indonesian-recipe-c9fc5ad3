"""One Perfect Dish: Rawon Surabaya.

Writes one concrete Indonesian recipe to entry.txt: the dish, its
ingredients with amounts, and clear steps a home cook can follow.
The sealed gate wants 1 to 1000 characters of UTF-8 text, so the
program checks the length before it writes.
"""

import os

RECIPE = """RAWON SURABAYA - Black Kluwek Beef Soup (serves 4)

Dark, earthy, deeply savoury: beef braised until it yields to a fork, in a black kluwek broth scented with lemongrass and lime leaf.

Ingredients: 600 g beef shin, cubed; 4 kluwek nuts, flesh soaked in hot water; 8 shallots; 5 garlic cloves; 3 cm galangal; 2 lemongrass stalks, bruised; 3 kaffir lime leaves; 1.5 L water; 2 tbsp tamarind water; 1 tbsp palm sugar; salt; 100 g bean sprouts; 2 salted eggs, halved; sambal and prawn crackers.

1. Pound shallots, garlic, galangal and kluwek to a smooth paste.
2. Fry in 3 tbsp hot oil over medium heat, 5 minutes, until dark and fragrant and the oil separates.
3. Add beef, lemongrass and lime leaves; stir 3 minutes until coated black.
4. Add water, boil, then simmer covered on low for 90 minutes until the beef is tender.
5. Stir in tamarind, palm sugar and salt; simmer 10 minutes more until glossy and rich.
Serve over steamed rice with bean sprouts, salted egg, sambal and crackers."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE.strip() + "\n"
    body = text.strip()
    assert 1 <= len(body) <= 1000, f"entry length {len(body)} outside 1-1000"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "entry.txt read-back mismatch"
    assert "rawon" in back.lower() and "kluwek" in back.lower()
    assert "90 minutes" in back and "salted egg" in back


if __name__ == "__main__":
    main()
