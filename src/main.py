from .calculator import Calculator

def main():
    # Open the file to store results
    with open("final_result.txt", "w", encoding="utf-8") as f:
        def print_and_write(*args, **kwargs):
            """Helper to print to console and write to file."""
            print(*args, **kwargs)
            print(*args, **kwargs, file=f)

        # instantiate calculators
        c1 = Calculator()
        c2 = Calculator()

        if id(c1) == id(c2):
            print_and_write("same Calculator instance")
        else:
            print_and_write("different Calculator instances")

        # Individual tests
        tests = [
            ('c1.add(1, 2)', c1.add(1, 2)),
            ('c2.add(8, 3)', c2.add(8, 3)),
            ('c1.add("1", "1")', c1.add("1", "1")),
            ('c1.add("X", "V")', c1.add("X", "V")),
            ('c2.factorize(99)', c2.factorize(99)),
            ('c1.add("1", "1.600")', c1.add("1", "1.600")),
            ('c1.add("three", "1.600")', c1.add("three", "1.600")),
            ('c1.add("cinco", "siete")', c1.add("cinco", "siete")),
            ('c1.add("семь", "восемь")', c1.add("семь", "восемь")),
            ('c1.add("III", "   VIII")', c1.add("III", "   VIII")),
            ('c1.add("三", "五")', c1.add("三", "五")),
            ('c1.add("0", "X")', c1.add("0", "X")),
            ('c2.add("ocho", "nueve")', c2.add("ocho", "nueve")),
            ('c2.sub("ocho", "nueve")', c2.sub("ocho", "nueve")),
            ('c2.mul("ocho", "nueve")', c2.mul("ocho", "nueve")),
            ('c2.div("ocho", "dos")', c2.div("ocho", "dos")),
            ('c2.factorize("три")', c2.factorize("три")),
            ('c2.factorize("X")', c2.factorize("X")),
            ('c2.factorize("ocho")', c2.factorize("ocho")),
            ('c2.factorize(3+5)', c2.factorize(3+5)),
            ('c2.factorize(27)', c2.factorize(27)),
            ('c2.factorize(1092)', c2.factorize(1092)),
            ('c2.factorize(32768)', c2.factorize(32768)),
            ('c2.factorize(10952347)', c2.factorize(10952347)),
            ('c2.factorize(100000039)', c2.factorize(100000039)),
        ]

        # Print all results
        for idx, (expr, result) in enumerate(tests, start=1):
            spacing = "\t" if len(expr) > 15 else "\t\t"
            print_and_write(f'{idx:2d}: {expr}{spacing}-> {result}')

if __name__ == "__main__":
    main()
