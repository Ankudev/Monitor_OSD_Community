"""Polska odmiana rzeczowników w komunikatach tworzonych przez aplikację."""


def count(value: int | None, forms):
    """Dobiera formę rzeczownika do liczby. Obsługuje wyjątki dla końcówek od 12 do 14."""
    if value is None:
        return f"— {forms[2]}"
    if value == 1:
        form = forms[0]
    elif isinstance(value, int) and 2 <= value % 10 <= 4 and not 12 <= value % 100 <= 14:
        form = forms[1]
    else:
        form = forms[2]
    return f"{value} {form}"
