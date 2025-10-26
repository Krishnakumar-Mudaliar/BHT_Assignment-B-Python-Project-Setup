# calculator.py
import threading
import re
from math import sqrt

class CalculatorMeta(type):
    """Singleton metaclass for Calculator."""
    _instance_lock = threading.Lock()
    _instance = None

    def __call__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    cls._instance = super().__call__(*args, **kwargs)
        return cls._instance


class Calculator(metaclass=CalculatorMeta):
    """A multilingual calculator that supports named numbers and basic math."""

    # base words mapping
    _base_map = {
        # English (up to 100)
        "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
        "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
        "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
        "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20,
        "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
        "eighty": 80, "ninety": 90, "hundred": 100, "thousand": 1000,

        # Spanish
        "cero": 0, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5,
        "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10,

        # German
        "null": 0, "eins": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5,
        "sechs": 6, "sieben": 7, "acht": 8, "neun": 9,

        # Russian (Cyrillic)
        "ноль": 0, "один": 1, "два": 2, "три": 3, "четыре": 4, "пять": 5,
        "шесть": 6, "семь": 7, "восемь": 8, "девять": 9,

        # Chinese numerals
        "零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
        "六": 6, "七": 7, "八": 8, "九": 9,

        # Latin numerals
        "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9,"X":10
    }

    def _to_number(self, x):
        """Convert input x (number, word, or numeral) to int/float."""
        if isinstance(x, (int, float)):
            return x

        if isinstance(x, str):
            s = x.strip().lower()

            # Try direct match
            if s in self._base_map:
                return self._base_map[s]

            # Try composite numbers like “twenty one” or “ninety nine”
            if re.match(r"^[a-z\s-]+$", s):
                parts = re.split(r"[\s-]+", s)
                total = 0
                current = 0
                for p in parts:
                    if p not in self._base_map:
                        raise ValueError(f"Unknown number word: {p}")
                    value = self._base_map[p]
                    if value == 100 or value == 1000:
                        current = max(1, current) * value
                    else:
                        current += value
                total += current
                return total

            # Try numeric string
            try:
                return float(s) if "." in s else int(s)
            except ValueError:
                pass

        raise ValueError(f"Cannot convert {x!r} to number")

    def add(self, a, b): return self._to_number(a) + self._to_number(b)
    def sub(self, a, b): return self._to_number(a) - self._to_number(b)
    def mul(self, a, b): return self._to_number(a) * self._to_number(b)

    def div(self, a, b):
        x, y = self._to_number(a), self._to_number(b)
        if y == 0:
            raise ZeroDivisionError("division by zero")
        return x / y

    def factorize(self, n):
        """Return prime factors of integer n."""
        nn = int(self._to_number(n))
        if nn < 2:
            raise ValueError("Number must be ≥ 2 to factorize")
        factors = []
        d = 2
        while d * d <= nn:
            while nn % d == 0:
                factors.append(d)
                nn //= d
            d += 1
        if nn > 1:
            factors.append(nn)
        return factors
