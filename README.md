# Beyond Vancomycin | Review quality checks

Check an anti-infective review for reused comparison arms before evidence synthesis.

**Scope.** This repository contains a new, AI-assisted technical companion with invented fixtures. It contains no original study analysis, study dataset, manuscript, results or journal submission materials. Passing these checks does not reproduce or validate a review.

The research question concerns patient-specific dosing of systemic anti-infectives other than vancomycin. One report can describe several interventions sharing a comparator. Treating all contrasts as independent can count one group twice.

## How to check a comparison set

1. Document the eligible population, intervention, comparator, endpoint and follow-up time in the review protocol.
2. Map reports of the same study and assign stable population and arm codes. Use one record per proposed contrast.
3. Check the proposed independent comparisons. Resolve flagged overlaps with the review team before any pooling.

Run these commands from a fresh checkout.

~~~sh
python pools.py examples/independent.csv
python pools.py examples/shared.csv
~~~

The first file should produce zero flags. The second intentionally returns one flag for the repeated comparator. The exact CSV header is `pool,study,population,intervention,comparator,endpoint,window`. Use UTF-8. All fields are required. Surrounding spaces and letter case are ignored.

Within each pool, the tool checks endpoint and window consistency, repeated comparisons, identical arms and reused arms within a study and population. Sharing across separate pools is allowed. Record numbers count the header as record one.

## Limits

Different labels may conceal overlapping cohorts. A shared arm can be valid with an appropriate covariance model. A flag requires adjudication. The tool cannot select an effect measure, verify independence, assess bias, or fit a meta-analysis. It does not establish the eligibility of any published study.

## Installation and tests

Python 3.11 or newer, standard library only. No installation or network access is needed. Run `python -m unittest discover -s tests -v`. Continuous integration runs the tests on Python 3.11 and 3.13. Commands return 0 for clean inputs and a nonzero status for discrepancies or invalid input. Only use non-identifying data locally. Never submit review records in an issue.

## Attribution and reuse

Ahmed Alaqab maintains this technical companion. Codex assisted with implementation and tests. Cite the software separately from any study using [CITATION.cff](CITATION.cff) and the exact Git commit. No rights to research materials are granted. No open-source license has been selected for this tool.
