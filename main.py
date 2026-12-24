TEXT = "Toast a soft sesame bun; smash 45g/1.6oz patty, salt, sear; melt American cheese; add 1tsp ketchup, 1tsp mustard, 1tbsp onion, 2 pickles; wrap, rest, steam."

import os

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
