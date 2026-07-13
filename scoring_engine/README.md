# Scoring Engine Package

This package scores anonymized conversation records. It must not receive raw submissions.

## File Map

- `baseline.py`: transparent keyword baseline and scoring output shape.
- `cli.py`: command-line wrapper around the baseline scorer.
- `__init__.py`: exports `score_record` for tests and future callers.

## Current Baseline

The scorer is deterministic and intentionally simple. It checks anonymized message text
for rubric keywords and returns dimension scores, confidence values, evidence keywords,
and `validated_for_claims: false`.

This is useful for wiring the pipeline together. It is not a validated research model.

## First Place To Edit

Add or adjust dimensions in `baseline.py`, then add synthetic tests in
`tests/test_baseline.py`. Keep examples anonymized.
