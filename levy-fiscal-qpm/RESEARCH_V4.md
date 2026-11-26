# V4 — GFA and rational expectations audit (2026-11-26)

PureMacro 6.6.0 was installed from the original user-supplied wheel and used for LP-IV, proxy-SVAR and GENSYS. The full V4 research archive delivered in the conversation includes scripts 11–14, frozen inputs, tables, figures, checksums, dependency versions and the revised manuscript. This note is not a byte-for-byte mirror of that archive.

## Narrative instruments

The original IMF Global Fiscal Actions Stata dataset contains 60,504 rows and 49 variables. Brazil: 429 report-quarter/timing records, 143 quarters (1990Q1–2025Q3). These are not independent events. Five exploratory proxies use the ordinal intensity scores by timing and motivation. No retrospective/current/future rows are summed; unclassified or suspended actions are left missing. The GFA source text is not deposited here.

- 3,771 of 3,780 LP-IV horizon estimates returned; one specification failed numerical conditioning. Anderson–Rubin sets: 543 bounded, 1,901 all real, 1,327 unbounded rays.
- Four horizon estimates exceed the single-instrument effective F critical value of about 23.11 for 10% worst-case bias; all are sparse long-term-motive proxy specifications. These are not independent tests.
- 60 PureMacro proxy-SVAR specifications, all stable reduced forms; seven bounded impact AR sets. Strongest unrestricted VAR effective F = 28.71, versus 4.89 with one lag. Six nonzero report quarters, five in estimation sample. Block-exogenous VAR HAC squared t = 18.43 with two lags and 0.60 with one. Removing 2011Q3 or 2018Q4 lowers the two-lag statistic to 10.62 or 11.84.
- Negative-control and predictability diagnostics do not establish exclusion; the stronger unrestricted VAR implies a response of world oil prices to Brazilian fiscal news. No causal claims from these proxies. No bootstrap confidence bands for dynamic proxy-SVAR IRFs in V4.

## QPM

GENSYS canonical stationary system: 18 variables + seven expectation coordinates, two fiscal innovations, seven forecast-error directions. Thirty combinations of fiscal-feedback magnitude and assumed risk-premium slope; 22 existence/uniqueness successes, eight failures. At fiscal feedback .10 and assumed risk slope .10, eight unstable roots and seven forecast-error directions, no stable solution for specified innovations. At alternative feedback .30 and assumed slope .10, existence and uniqueness, spectral radius .961278; maximum original-equation/forecast residual below 7e-15. The alternative closure's surprise one-quarter primary deficit impulse agrees with the independent V3 finite-horizon solver to within 4e-15 across six variables and 40 quarters.

These are tests of the reconstruction, not the IMF's original unpublished implementation. Exact Box 7 replication remains incomplete. R runtime unavailable; previous R parity script not executed. Annual private investment series remains limited to 2016; quarterly private investment split remains unresolved.

Sources: IMF GFA (Ahir et al. 2026, WP 26/221), https://data.imf.org/en/datasets/IMF%3AWP_GFA/IMF%3AGFA ; IMF Country Report 26/191, Annex V and Box 7; Sims (2002), Solving linear rational expectations models; PureMacro 6.6.0.
