import os

LINE = (
    "Yesterday I held a whole paycheck; today, after your $96 jeans went "
    "on four 'painless' Klarna payments, I hold $4.08, a folded receipt, "
    "and three more Mondays already booked inside me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
