import unittest
from fractions import Fraction
from backend import verification as v

FIELD=dict(type="rational",min="0",max="1",unit="u")
class SymbolicTests(unittest.TestCase):
    def run_case(self,a,b,fields=None):
        return v.compare(fields or {"x":FIELD},a,b,[],"symbolic")
    def test_adjacent_exact_thresholds(self):
        r=self.run_case(["lt","x","1/3"],["lt","x","3333334/10000000"])
        x=Fraction(r["witness"]["input"]["x"])
        self.assertTrue(Fraction(1,3)<=x<Fraction(3333334,10000000))
    def test_open_cell(self):
        r=self.run_case(["all",["gt","x","1/3"],["lt","x","1/2"]],["gt","x","2"])
        x=Fraction(r["witness"]["input"]["x"])
        self.assertTrue(Fraction(1,3)<x<Fraction(1,2))
    def test_singleton_boundary(self):
        r=self.run_case(["ge","x","1"],["gt","x","1"])
        self.assertEqual(r["witness"]["input"]["x"],"1")
    def test_equal_negated_duplicate(self):
        r=self.run_case(["all",["eq","x","0.5"],["eq","x","1/2"]],["not",["ne","x","1/2"]])
        self.assertEqual(r["status"],"equivalent_within_partitions")
    def test_multiple_axes(self):
        f={"x":FIELD,"y":FIELD,"flag":{"type":"bool"}}
        a=["all",["eq","x","1/4"],["ne","y","1/4"],["eq","flag",True]]
        self.assertEqual(self.run_case(a,["gt","x","2"],f)["witness"]["old"],True)
    def test_budget(self):
        f={str(k):FIELD for k in []}
        f={"x"+str(k):FIELD for k in range(10)}
        r=self.run_case(["lt","x0","1/2"],["eq","x0","1/2"],f)
        self.assertEqual(r["status"],"resource_limit")
    def test_invalid_inputs(self):
        for node in (["lt","x","y"],["sin","x","0"],["eq","x",True]):
            with self.assertRaises(ValueError):self.run_case(node,["eq","x","1"])
        with self.assertRaises(ValueError):self.run_case(["eq","x","1"],["eq","x","2"],{"x":dict(FIELD,min="2")})
    def test_integer_crosscheck(self):
        f={"x":{"type":"int","min":0,"max":8,"unit":"u"}}
        for op in ("eq","ne","lt","gt","le","ge"):
            for k in range(9):
                a,b=[op,"x",k],["gt","x",5]
                self.assertEqual(bool(self.run_case(a,b,f)["witness"]),bool(v.compare(f,a,b,[])["witness"]))

