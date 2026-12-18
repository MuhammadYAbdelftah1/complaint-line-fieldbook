# Complaint Line Fieldbook

> From the complaint line to the product roadmap.

## Like a child
A customer complains. We do not just say sorry. We count how many times it happened, find why, count the money lost, fix the cause, then check if the loss stopped.

## The 7 steps
1. Listen اسمع 2. Count عد 3. Cause سبب 4. Price سعر 5. Decide قرر 6. Test جرب 7. Review راجع

## Start in 10 minutes
```bash
python3 scripts/analyze.py data/synthetic/signals.csv
python3 scripts/validate_case.py cases/case-001-synthetic-example.md
python3 -m unittest discover -s tests -v
```

Evidence grades: A measured real, B field note, C published source, D synthetic example. Synthetic never becomes A.
No invented stories. No client secrets. One owner, one date, success limit written before test.
