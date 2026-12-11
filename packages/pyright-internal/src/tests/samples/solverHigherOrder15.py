# This sample pins the constraint solver's results for higher-order calls
# whose solution would otherwise be a recursive lower bound, which is
# widened to Unknown. They guard against leaking the callee's type
# variable (such as T@apply2), recursive types, false argument errors,
# and runaway solving.

from typing import Callable


def apply2[T](f: Callable[[T], T], x: T) -> T: ...


def h[T](f: Callable[[T], T], g: Callable[[T], T], x: T) -> T: ...


def wrap[S](a: S) -> list[S]: ...


def func1[T](x: T, y: list[T] | T) -> None:
    reveal_type(apply2(lambda a: [a], x), expected_text="list[Unknown] | T@func1")
    reveal_type(
        apply2(lambda a: [a, x], x),
        expected_text="list[Unknown | T@func1] | T@func1",
    )


def func2(n: int) -> None:
    reveal_type(apply2(wrap, n), expected_text="list[Unknown] | int")


def func3(n: int) -> None:
    reveal_type(
        h(wrap, wrap, n),
        expected_text="list[list[Unknown]] | int | list[list[list[Unknown]] | int] | list[list[list[Unknown]] | int | list[list[list[Unknown]] | int]]",
    )


def combinator1[A, B, C](f: Callable[[B, C, B], A]) -> Callable[[B, C], A]: ...


def combinator2[A, B, C](a: A, b: B, f: Callable[[A, B], C]) -> C: ...


def func4() -> None:
    reveal_type(
        combinator1(combinator2),
        expected_text="((Unknown, B@combinator2) -> C@combinator2, B@combinator2) -> C@combinator2",
    )
