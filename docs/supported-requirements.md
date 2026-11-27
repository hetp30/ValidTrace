# Supported requirements and imports

| Input | Accepted form |
|---|---|
| JSON revision | Exactly fields, expression and depends_on. Duplicate keys are rejected. Stable requirement ID and source digest accompany the revision. |
| Test CSV | Column headers input,expected. Input is a quoted JSON object containing exactly the declared fields. Expected is true or false. Up to 128 rows. |
| UTF-8 text | Stored as an unmodeled source with a line anchor. Supply a structured revision before assessment. |

Each document is limited to 32 KiB. Declare at most 16 fields. Boolean and enum members support equality and inequality. Bounded integer and rational fields additionally support strict and inclusive ordering. Rational constants are decimal, integer, or fraction strings. Numeric declarations require explicit units. Predicates compare one field to one typed literal. Combine them with all, any, or unary not. Expression depth is below eight and at most 256 nodes are accepted.

There is no unit conversion, temporal logic, inter-field arithmetic, statistical inference or free-text approval. Comparing incompatible schemas returns a validation error. Finite mode cannot exhaust a continuous range. Both strategies limit traversal to 8,192 representative assignments. Read resource_limit and inconclusive as open results.
