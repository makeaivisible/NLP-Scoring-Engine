# Scoring Examples

This folder holds synthetic anonymized scoring inputs.

`anonymized_conversation.json` is shaped like the anonymization service output and can be
used with the CLI:

```bash
python -m scoring_engine.cli examples/anonymized_conversation.json
```

Examples in this repo should never contain raw contributor conversations or identifying
details.
