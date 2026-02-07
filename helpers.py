import re


def extract_price(price_text: str) -> str | None:
    """Извлекает числовое значение из строки с ценой."""
    numbers = re.findall(r"\d+", price_text)
    return numbers[0] if numbers else None
