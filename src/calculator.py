# calculator.py
import threading
import re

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
    """Multilingual and multi-numeral calculator with singleton behavior."""

    # Base map for multiple languages
    _base_map = {
        # English
        "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
        "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
        "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
        "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
        "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
        "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
        "hundred": 100, "thousand": 1000,

        # Spanish
        "cero": 0, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5,
        "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10,

        # German
        "null": 0, "eins": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5,
        "sechs": 6, "sieben": 7, "acht": 8, "neun": 9, "zehn": 10,

        # Russian
        "ноль": 0, "один": 1, "два": 2, "три": 3, "четыре": 4, "пять": 5,
        "шесть": 6, "семь": 7, "восемь": 8, "девять": 9, "десять": 10,

        # Chinese numerals
        "零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
        "六": 6, "七": 7, "八": 8, "九": 9, "十": 10,
    }

    # Roman numeral map
    _roman_map = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    def _roman_to_int(self, roman):
        """Convert Roman numerals (I–M) to integer."""
        roman = roman.upper()
        total, prev = 0, 0
        for c in reversed(roman):
            if c not in self._roman_map:
                raise ValueError(f"Invalid Roman numeral: {roman}")
            val = self._roman_map[c]
            if val < prev:
                total -= val
            else:
                total += val
                prev = val
        return total

    def _to_number(self, x):
        """Convert any input (word, numeral, or symbol) into a float or int."""
        if isinstance(x, (int, float)):
            return x

        if isinstance(x, str):
            s = x.strip()

            # 1️⃣ Try numeric strings directly
            try:
                return float(s) if "." in s else int(s)
            except ValueError:
                pass

            # 2️⃣ Try Roman numerals first
            roman_str = s.upper().replace(" ", "")
            if all(c in self._roman_map for c in roman_str):
                return self._roman_to_int(roman_str)

            # 3️⃣ Check base map (words)
            lower_s = s.lower()
            if lower_s in self._base_map:
                return self._base_map[lower_s]

            # 4️⃣ Composite words (e.g., "twenty one")
            if re.match(r"^[a-z\s-]+$", lower_s):
                parts = re.split(r"[\s-]+", lower_s)
                total, current = 0, 0
                for p in parts:
                    if p not in self._base_map:
                        raise ValueError(f"Unknown number word: {p}")
                    val = self._base_map[p]
                    if val in (100, 1000):
                        current = max(1, current) * val
                    else:
                        current += val
                total += current
                return total

            # 5️⃣ Unicode / Chinese numerals
            if s in self._base_map:
                return self._base_map[s]

        raise ValueError(f"Cannot convert {x!r} to number")

    # Arithmetic operations
    def add(self, a, b): return self._to_number(a) + self._to_number(b)
    def sub(self, a, b): return self._to_number(a) - self._to_number(b)
    def mul(self, a, b): return self._to_number(a) * self._to_number(b)

    def div(self, a, b):
        x, y = self._to_number(a), self._to_number(b)
        if y == 0:
            raise ZeroDivisionError("division by zero")
        return x / y

    def factorize(self, n):
        """Return prime factors of integer n (supports words, Roman, and numerals)."""
        num = int(self._to_number(n))
        if num < 2:
            raise ValueError("Number must be ≥ 2 to factorize")
        factors, d = [], 2
        while d * d <= num:
            while num % d == 0:
                factors.append(d)
                num //= d
            d += 1
        if num > 1:
            factors.append(num)
        return factors
