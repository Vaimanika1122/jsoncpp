# Task quality and novelty review

| Task | Distinct behavior | Acceptance focus |
|---|---|---|
| Array filter utility | Predicate-based array selection | const predicate input, order preservation, source unchanged |
| Flatten nested object | Flatten nested object members into joined keys | recursive traversal, separator, arrays as values, empty objects |
| JSON path lookup | Resolve a delimited path through nested values | missing path and type mismatch behavior |
| Object diff utility | Classify added, removed and changed object members | comparison semantics and result shape |
| Recursive object merge | Combine nested object trees | recursive object merge and scalar/array overwrite policy |

These are distinct inputs, outputs and observable behaviors, not five renamed versions of one operation. This is a design-level review, not upstream maintainer approval.

Before submission, manually confirm every instruction edge case is tested. Clarify merge conflict policy, diff result schema, path escaping and flatten key collisions. JSONCpp describes itself as mature/maintenance-mode and major new APIs are generally out of scope; present these as isolated task proposals, not accepted upstream roadmap work.
