"""Educational reasoner for named-class hierarchies and pairwise disjointness.

Not an OWL reasoner. Negative reachability is non-entailment, not negation.
All sample data is synthetic.
"""
from collections.abc import Mapping, Iterable


def ancestors(cls: str, parents: Mapping[str, Iterable[str]]) -> set[str]:
    """Return cls and every reachable superclass, including through cycles."""
    seen: set[str] = set()
    pending = [cls]
    while pending:
        current = pending.pop()
        if current not in seen:
            seen.add(current)
            pending.extend(parents.get(current, ()))
    return seen


def all_classes(asserted: Iterable[str], parents: Mapping[str, Iterable[str]]) -> set[str]:
    result: set[str] = set()
    for cls in asserted:
        result.update(ancestors(cls, parents))
    return result


def is_instance_of(asserted: Iterable[str], target: str,
                   parents: Mapping[str, Iterable[str]]) -> bool:
    """True if membership is entailed by the supported positive subclass rules."""
    return target in all_classes(asserted, parents)


def conflicts(asserted: Iterable[str], parents: Mapping[str, Iterable[str]],
              disjoint: Iterable[tuple[str, str]]) -> set[tuple[str, str]]:
    """Report known contradictory memberships; do not remove either assertion."""
    classes = all_classes(asserted, parents)
    return {(a, b) for a, b in disjoint if a in classes and b in classes}


def eligibility(below_threshold: bool | None, verified: bool | None,
                is_duplicate: bool | None) -> str:
    """Three-valued conjunction under an explicitly complete eligibility rule."""
    facts = (below_threshold, verified,
             None if is_duplicate is None else not is_duplicate)
    if False in facts:
        return "NOT_ELIGIBLE"
    if None in facts:
        return "UNKNOWN"
    return "ELIGIBLE"
