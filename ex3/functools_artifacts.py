from functools import reduce
from functools import partial
from functools import lru_cache
from functools import singledispatch
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    operations: dict[str, Callable[[Any, Any], Any]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }
    if operation not in operations:
        raise ValueError("operator must be Known")
    return reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "fire": partial(base_enchantment, 50, "fire"),
        "ice": partial(base_enchantment, 50, "ice"),
        "lightning": partial(base_enchantment, 50, "lighting"),
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatch(data: Any) -> str:
        return "Unknown spell type"

    @dispatch.register
    def _(data: int) -> str:
        return f"Damage spell deals {data} damage"

    @dispatch.register
    def _(data: str) -> str:
        return f"Enchantment: {data}"

    @dispatch.register
    def _(data: list) -> str:
        return f"Multi-cast: {len(data)} spells"

    return dispatch


def main() -> None:
    spell_powers = [32, 41, 40, 15, 49, 10]
    operations = ["add", "multiply", "max", "min"]

    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer(spell_powers, operations[0])}")
    print(f"Product: {spell_reducer(spell_powers, operations[1])}")
    print(f"Product: {spell_reducer(spell_powers, operations[2])}")

    print()
    print("Testing memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print()
    print("Testing spell dispatcher...")
    spell = spell_dispatcher()
    print(f"{spell(42)}")
    print(f"{spell("fireball")}")
    print(f"{spell(["s1", "s2", "s3"])}")


if __name__ == "__main__":
    main()
