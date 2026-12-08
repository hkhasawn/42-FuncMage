from collections.abc import Callable
from functools import wraps
import time
from typing import Any


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Spell completed in {end - start:.3f} seconds")
        print(f"Result: {result}!")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable[[int, str], str]) -> Any:
        @wraps(func)
        def wrapper(power: int, *args: Any, **kwargs: Any) -> Any:

            if power >= min_power:
                return func(power, *args, **kwargs)
            else:
                return "Insufficient power for this spell"

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decoraor(func: Callable) -> Any:
        @wraps(func)
        def wrapper(*args: Any, **kwagrs: Any) -> Any:
            for i in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwagrs)
                except Exception:
                    print("Spell failed, retrying..."
                          f"(attempt {i}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decoraor


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        for c in name:
            if not c.isalpha() and c != " ":
                return False
        return True

    def cast_spell(self, spell_name: str, power: int) -> Any:
        @power_validator(10)
        def do_cast(power: int, spell_name: str) -> str:
            return f"Successfully cast {spell_name} with {power} power"

        return do_cast(power, spell_name)


"""functions for main"""


@spell_timer
def fireball() -> str:
    time.sleep(0.1)
    return "Fireball cast!"


def main() -> None:
    print("Testing spell timer...")
    fireball()
    print()
    print("Testing retrying spell...")

    @retry_spell(3)
    def test_retry() -> None:
        raise Exception("Spell failed")

    test_retry()
    print("Waaaaaaagh spelled !")
    print()
    print("Testing MageGuild...")
    test = MageGuild()
    print(test.validate_mage_name("ohhh hh"))
    print(test.validate_mage_name("oh"))
    print(test.cast_spell("Lightning", 15))
    print(test.cast_spell("Lightning", 5))


if __name__ == "__main__":
    main()
