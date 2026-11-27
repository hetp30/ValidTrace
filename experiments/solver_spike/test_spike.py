import unittest
from fractions import Fraction

import z3

from spike import DOMAIN, EXISTING, NEW, OLD, Interval, compare


class UnknownSolver:
    """Inject UNKNOWN at a chosen check without depending on timeout timing."""

    def __init__(self, checks):
        self.checks = iter(checks)

    def set(self, **options):
        pass

    def add(self, *constraints):
        pass

    def check(self):
        return next(self.checks)

    def reason_unknown(self):
        return "injected unknown"


class SpikeTests(unittest.TestCase):
    def test_witness_is_exact_and_in_changed_interval(self):
        result = compare(OLD, NEW, DOMAIN)
        self.assertEqual(result.status, "different")
        self.assertIsInstance(result.witness, Fraction)
        self.assertTrue(6 < result.witness <= 8)
        self.assertEqual(result.outcomes, (True, False))

    def test_existing_suite_does_not_distinguish_revisions(self):
        expected = [(True, True), (True, True), (False, False)]
        self.assertEqual([(OLD.contains(t), NEW.contains(t)) for t in EXISTING], expected)

    def test_equivalence_only_within_domain(self):
        domain = Interval(Fraction(0), Fraction(6))
        self.assertEqual(compare(OLD, NEW, domain).status, "equivalent")

    def test_empty_domain_is_invalid(self):
        domain = Interval(Fraction(1), Fraction(0))
        self.assertEqual(compare(OLD, NEW, domain).status, "invalid")

    def test_fractional_witness_round_trips(self):
        value = Fraction(13, 2)
        result = compare(OLD, NEW, Interval(value, value))
        self.assertEqual((result.status, result.witness), ("different", value))

    def test_unsupported_bound(self):
        rule = Interval(Fraction(2), 6.0)
        self.assertEqual(compare(OLD, rule, DOMAIN).status, "unsupported")

    def test_both_checks_preserve_unknown(self):
        for checks in ((z3.unknown,), (z3.sat, z3.unknown)):
            with self.subTest(checks=checks):
                result = compare(OLD, NEW, DOMAIN, solver_factory=lambda: UnknownSolver(checks))
                self.assertEqual(result.status, "inconclusive")
                self.assertEqual(result.detail, "injected unknown")
                self.assertIsNone(result.witness)
