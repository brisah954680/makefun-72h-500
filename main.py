# chalk menu dances beside a steaming espresso cup
import os

TEXT = "Sell $125 same-day menu/price-list redesigns to cafes. Day1: list 60 cafes on Maps/Instagram, DM 30 with a free mockup screenshot. Day2: follow up, close 2 with 50% deposit. Day3: deliver, upsell $50 story templates. Four sales = $500."


# croissant crumbs sketch a tiny storefront map
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


# latte foam swirls into a tiny receipt
if __name__ == "__main__":
    main()
