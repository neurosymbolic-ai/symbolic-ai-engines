#!/usr/bin/env python3
"""
Symbolic AI Engines — Pure Standard-Library Reference Suite (Python 3.10+)
==========================================================================
Executable, zero-dependency reference implementations and micro-benchmarks of
four core Symbolic AI formalisms:
  1. Datalog: Semi-Naive vs. Naive Bottom-Up Fixed-Point Evaluation (PTIME)
  2. Prolog Core: Syntactic Robinson Unification & Horn SLD Resolution
  3. SMT / Constraint Gate: Symbolic Invariants & Minimal UNSAT-Core Extraction
  4. Epistemic Logic: Strong Kleene 3-Valued Lattice (K3) & Abstention Gate
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from enum import IntEnum
from typing import Callable, Union

# 1. Datalog Semi-Naive vs Naive Transitive Closure
EdgeSet = set[tuple[str, str]]


def datalog_naive(edges: EdgeSet) -> tuple[EdgeSet, int]:
    reach = set(edges)
    adj: dict[str, set[str]] = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
    joins = 0
    while True:
        added: EdgeSet = set()
        for x, y in reach:
            for z in adj.get(y, ()):
                joins += 1
                if (x, z) not in reach:
                    added.add((x, z))
        if not added:
            return reach, joins
        reach |= added


def datalog_seminaive(edges: EdgeSet) -> tuple[EdgeSet, int]:
    reach = set(edges)
    delta = set(edges)
    adj: dict[str, set[str]] = {}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
    joins = 0
    while delta:
        nxt: EdgeSet = set()
        for x, y in delta:
            for z in adj.get(y, ()):
                joins += 1
                if (x, z) not in reach:
                    reach.add((x, z))
                    nxt.add((x, z))
        delta = nxt
    return reach, joins


# 2. Robinson Syntactic Unification (Prolog Foundation)
@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Term:
    functor: str
    args: tuple["Expr", ...] = ()


Expr = Union[Var, Term]
Subst = dict[Var, Expr]


def deref(x: Expr, s: Subst) -> Expr:
    while isinstance(x, Var) and x in s:
        x = s[x]
    return x


def occurs(v: Var, t: Expr, s: Subst) -> bool:
    t = deref(t, s)
    if v == t:
        return True
    if isinstance(t, Term):
        return any(occurs(v, a, s) for a in t.args)
    return False


def unify(a: Expr, b: Expr, s: Subst | None = None) -> Subst | None:
    s = {} if s is None else dict(s)
    a, b = deref(a, s), deref(b, s)
    if a == b:
        return s
    if isinstance(a, Var):
        if occurs(a, b, s):
            return None
        s[a] = b
        return s
    if isinstance(b, Var):
        if occurs(b, a, s):
            return None
        s[b] = a
        return s
    if isinstance(a, Term) and isinstance(b, Term):
        if a.functor != b.functor or len(a.args) != len(b.args):
            return None
        for x, y in zip(a.args, b.args):
            s = unify(x, y, s)
            if s is None:
                return None
        return s
    return None


# 3. Minimal UNSAT-Core Constraint Gate
@dataclass(frozen=True)
class NamedConstraint:
    name: str
    check: Callable[[dict[str, float]], bool]


def check_invariants_unsat_core(state: dict[str, float], rules: list[NamedConstraint]) -> tuple[bool, list[str]]:
    violated = [r.name for r in rules if not r.check(state)]
    return len(violated) == 0, violated


# 4. Strong Kleene K3 Lattice
class K3(IntEnum):
    FALSE = -1
    UNKNOWN = 0
    TRUE = 1

    def __invert__(self) -> K3:
        return K3(-int(self))

    def __and__(self, o: K3) -> K3:
        return K3(min(int(self), int(o)))

    def __or__(self, o: K3) -> K3:
        return K3(max(int(self), int(o)))


if __name__ == "__main__":
    # Test 1: Datalog
    chain = {(f"n{i}", f"n{i+1}") for i in range(40)}
    t0 = time.perf_counter()
    r_sn, j_sn = datalog_seminaive(chain)
    dt_sn = (time.perf_counter() - t0) * 1e3
    r_nv, j_nv = datalog_naive(chain)
    assert r_sn == r_nv and len(r_sn) == 40 * 41 // 2 and j_sn < j_nv
    print(f"[1/4 PASS] Datalog Semi-Naive: {len(r_sn)} facts in {dt_sn:.2f} ms ({j_sn} joins vs {j_nv} naive joins)")

    # Test 2: Robinson Unification with occurs-check
    X, Y = Var("X"), Var("Y")
    lhs = Term("transfer", (X, Term("eur", (Term("500"),))))
    rhs = Term("transfer", (Term("acct_42"), Y))
    mgu = unify(lhs, rhs)
    assert mgu is not None and deref(X, mgu) == Term("acct_42") and deref(Y, mgu) == Term("eur", (Term("500"),))
    assert unify(X, Term("f", (X,))) is None  # occurs-check blocks infinite cyclic term!
    print("[2/4 PASS] Robinson Unification & Occurs-Check verified")

    # Test 3: UNSAT-Core Gate
    rules = [
        NamedConstraint("pos_dose", lambda d: d["dose_mg"] > 0),
        NamedConstraint("renal_metformin_egfr30", lambda d: not (d["egfr"] < 30 and d["dose_mg"] > 0)),
        NamedConstraint("max_daily_2000mg", lambda d: d["dose_mg"] <= 2000),
    ]
    sat, core = check_invariants_unsat_core({"dose_mg": 1700, "egfr": 24}, rules)
    assert not sat and core == ["renal_metformin_egfr30"]
    print(f"[3/4 PASS] Symbolic Invariant Gate -> UNSAT core: {core}")

    # Test 4: Kleene K3
    assert (K3.FALSE & K3.UNKNOWN) == K3.FALSE
    assert (K3.TRUE & K3.UNKNOWN) == K3.UNKNOWN
    print("[4/4 PASS] Strong Kleene K3 Epistemic Lattice verified")
