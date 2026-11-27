"""Isolated VT-001 feasibility experiment for inclusive rational intervals."""

from dataclasses import dataclass
from fractions import Fraction

import z3


@dataclass(frozen=True)
class Interval:
    low: Fraction
    high: Fraction

    def contains(self, value: Fraction) -> bool:
        return self.low <= value <= self.high


@dataclass(frozen=True)
class Result:
    status: str
    witness: Fraction | None = None
    outcomes: tuple[bool, bool] | None = None
    detail: str = ""


def encode(interval: Interval, value: z3.ArithRef) -> z3.BoolRef:
    return z3.And(z3.RealVal(str(interval.low)) <= value,
                  value <= z3.RealVal(str(interval.high)))


def compare(old: Interval, new: Interval, domain: Interval, *, solver_factory=z3.Solver):
    for interval in (old, new, domain):
        if not isinstance(interval, Interval):
            return Result("unsupported", detail="Expected inclusive intervals.")
        if not isinstance(interval.low, Fraction) or not isinstance(interval.high, Fraction):
            return Result("unsupported", detail="Bounds must be exact Fractions.")

    value = z3.Real("temperature")
    solver = solver_factory()
    solver.set(timeout=1000)
    solver.add(encode(domain, value))
    domain_status = solver.check()
    if domain_status == z3.unsat:
        return Result("invalid", detail="Shared domain is empty.")
    if domain_status == z3.unknown:
        return Result("inconclusive", detail=solver.reason_unknown())

    solver.add(z3.Xor(encode(old, value), encode(new, value)))
    diff_status = solver.check()
    if diff_status == z3.unsat:
        return Result("equivalent", detail="Equivalent within the shared domain.")
    if diff_status == z3.unknown:
        return Result("inconclusive", detail=solver.reason_unknown())

    model_value = solver.model().eval(value, model_completion=True)
    if not z3.is_rational_value(model_value):
        return Result("inconclusive", detail="Model did not return an exact rational.")
    witness = Fraction(model_value.numerator_as_long(), model_value.denominator_as_long())
    outcomes = (old.contains(witness), new.contains(witness))
    if not domain.contains(witness) or outcomes[0] == outcomes[1]:
        return Result("inconclusive", detail="Independent witness check failed.")
    return Result("different", witness, outcomes)


OLD = Interval(Fraction(2), Fraction(8))
NEW = Interval(Fraction(2), Fraction(6))
DOMAIN = Interval(Fraction(0), Fraction(10))
EXISTING = (Fraction(2), Fraction(5), Fraction(9))


if __name__ == "__main__":
    print(compare(OLD, NEW, DOMAIN))
    for test in EXISTING:
        print(test, OLD.contains(test), NEW.contains(test))
    print(compare(OLD, NEW, Interval(Fraction(0), Fraction(6))))
    print(compare(OLD, NEW, Interval(Fraction(1), Fraction(0))))
