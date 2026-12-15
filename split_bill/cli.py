import sys

from .core import format_euros, parse_amount, split


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    if len(arguments) < 2:
        print("Uso: python -m split_bill IMPORTE PERSONA [PERSONA ...]")
        return 1

    try:
        total = parse_amount(arguments[0])
        shares = split(total, arguments[1:])
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    for name, cents in shares.items():
        print(f"{name}: {format_euros(cents)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
