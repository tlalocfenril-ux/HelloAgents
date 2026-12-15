from typing import Iterable


def parse_amount(text: str) -> int:
    if not isinstance(text, str):
        raise ValueError("El importe debe ser texto")

    normalized = text.strip().replace(",", ".")
    if not normalized:
        raise ValueError("El importe no puede estar vacio")

    try:
        euros, separator, decimals = normalized.partition(".")
        if separator:
            if len(decimals) > 2:
                raise ValueError("El importe puede tener como maximo dos decimales")
            if not decimals.isdigit():
                raise ValueError("El importe no es valido")
        if not euros.isdigit():
            raise ValueError("El importe no es valido")
    except AttributeError:
        raise ValueError("El importe no es valido")

    cents = int(euros) * 100
    if separator:
        cents += int(decimals.ljust(2, "0"))
    return cents


def split(total: int, people: Iterable[str]) -> dict[str, int]:
    if not isinstance(total, int) or isinstance(total, bool):
        raise ValueError("El total debe expresarse en centimos")
    if total < 0:
        raise ValueError("El total no puede ser negativo")

    names = list(people)
    if not names:
        raise ValueError("Debe haber al menos una persona")
    if any(not isinstance(name, str) or not name.strip() for name in names):
        raise ValueError("Los nombres no pueden estar vacios")
    if len(set(names)) != len(names):
        raise ValueError("Los nombres deben ser distintos")

    base, remainder = divmod(total, len(names))
    return {
        name: base + (1 if index < remainder else 0)
        for index, name in enumerate(names)
    }


def format_euros(cents: int) -> str:
    if not isinstance(cents, int) or isinstance(cents, bool):
        raise ValueError("El importe debe expresarse en centimos")
    if cents < 0:
        raise ValueError("El importe no puede ser negativo")

    euros, remaining_cents = divmod(cents, 100)
    return f"{euros},{remaining_cents:02d}"
