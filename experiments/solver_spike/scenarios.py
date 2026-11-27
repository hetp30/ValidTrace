"""Synthetic feasibility checks. Each witness is rechecked outside Z3."""
from fractions import Fraction
import z3


def verify(label, variables, domain, old, new, decode, evaluate):
    solver = z3.Solver()
    solver.set(timeout=1000)
    solver.add(domain)
    if solver.check() != z3.sat:
        raise RuntimeError(f"{label}: domain not verified")
    solver.add(z3.Xor(old, new))
    if solver.check() != z3.sat:
        raise RuntimeError(f"{label}: witness not verified")
    model = solver.model()
    values = decode([model.eval(v, model_completion=True) for v in variables])
    valid, first, second = evaluate(*values)
    if not valid or first == second:
        raise AssertionError(f"{label}: independent witness check failed")
    print(label, values, first, second)
    return values


def run():
    m = z3.Real("measurement")
    c, a = z3.Bools("calibration authorized")
    new = z3.And(m >= 95, c, a)
    for label, alternate, predicate in [
        ("VT-002 revision / omitted authorization", z3.And(m >= 95,c), lambda x,c,a: x>=95 and c),
        ("VT-002 omitted calibration", z3.And(m >= 95,a), lambda x,c,a: x>=95 and a),
    ]:
        verify(label,[m,c,a],z3.And(m>=0,m<=100),alternate,new,
               lambda v:(Fraction(v[0].as_fraction()),z3.is_true(v[1]),z3.is_true(v[2])),
               lambda x,c,a:(0<=x<=100,predicate(x,c,a),x>=95 and c and a))

    n,r = z3.Ints("credits role")
    roles = ("operator","supervisor","viewer")
    domain = z3.And(n>=0,n<=2000,r>=0,r<3)
    revised = z3.Or(z3.And(r==0,n<=500),z3.And(r==1,n<=1000))
    for label, alternate, predicate in [
        ("VT-003 revision",z3.And(n<=1000,r<2),lambda x,role: x<=1000 and role in roles[:2]),
        ("VT-003 strict comparator",z3.Or(z3.And(r==0,n<=500),z3.And(r==1,n<1000)),
         lambda x,role: (role=="operator" and x<=500) or (role=="supervisor" and x<1000)),
    ]:
        verify(label,[n,r],domain,alternate,revised,
               lambda v:(v[0].as_long(),roles[v[1].as_long()]),
               lambda x,role:(0<=x<=2000 and role in roles,predicate(x,role),
                              (role=="operator" and x<=500) or (role=="supervisor" and x<=1000)))


if __name__ == "__main__":
    run()

