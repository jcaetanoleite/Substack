# V3 research update — 26 November 2026

Editorial order: six numbered replies to Wray, Pimentel, Furno and Huerta Ojeda (Levy Public Policy Brief 160), then a distinct technical section explaining the IMF QPM and fiscal-deficit transmission. Main prose: approximately 4,507 words excluding the model section, headings, figures/captions and technical appendices.

## New executed Python exercises

- Annual private/public fixed investment, IMF PGCS A.223.priv_rinv and A.223.publ_rinv, 1980–2016, with WDI GDP and government-consumption growth. No interpolation. For 1996–2016, the private-investment impact coefficient for public investment growth is −0.149902 (95% HAC: −0.410551, 0.110748); horizons 1 and 2: −0.097808 and −0.091009. For consumption growth the coefficients are 2.151212, 5.535554, 8.548808. Conditional associations, not causal multipliers.
- Focus next-year primary-balance forecast revisions, 2014Q2–2025Q4, BCB Olinda ExpectativasMercadoAnuais, fixed forecast target within differences, baseCalculo=0, at least five respondents. 360 LP-IV specifications and six proxy-SVAR specifications; weak/unvalidated instrument. Baseline first-stage HAC squared t-statistics: deficit change 1.986294; consumption 1.031151; quarterly primary flow 2.052453. Anderson–Rubin confidence sets frequently unbounded. No claim of causal identification.
- QPM simulations: 80/120/160/240 quarters, structural improvement and deterioration of 0.6 GDP points at quarter eight, plus separate one-quarter primary deficit innovation of 1 annualised GDP point. With published fiscal feedback magnitude .10 and assumed premium slope .10, terminal max rises 5.078855 to 10.303532. Alternative feedback .30 (not IMF calibration), same assumed premium slope: terminal max falls .388264 to .000699. Quarter-eight structural deterioration under alternative closure: rate +.308256 pp; inflation +.188218 pp; appreciation −.233901%; gap +.052629 pp; interest bill +.204850 GDP pp; debt +.512335 GDP pp. Exact linear sign symmetry. Small residuals and finite-horizon convergence do not prove formal RE determinacy.

## Audit

IMF Country Report 26/191, Box 7 p.26, Annex V pp.73–76: https://www.imf.org/-/media/files/publications/cr/2026/english/1braea2026001.pdf
Published table lacks several coefficients and the quarterly recommended-scenario reference debt path. IS monetary-conditions sign, Phillips weights' labels and fiscal reaction sign require explicit choices. Exact Box 7 replication remains incomplete. R Matrix solver and parity test supplied in the local V3 archive, not executed because R is unavailable in the runtime. GFA narrative bulk ZIP download failed; no simulated instruments used.

Full local research archive levy_fiscal_qpm_v3.zip includes frozen inputs, Python scripts 07–09, independent R solver 10, tables, figures, V2 preserved manuscript, V3 revised manuscript, SHA256 checksums, source/lineage notes. This GitHub research note is not a byte-for-byte mirror of the archive.

Sources: https://www.levyinstitute.org/wp-content/uploads/2026/11/ppb_160-1.pdf ; https://api.db.nomics.world/v22/series/IMF/PGCS/A.223.priv_rinv?observations=1 ; https://api.db.nomics.world/v22/series/IMF/PGCS/A.223.publ_rinv?observations=1 ; https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/ExpectativasMercadoAnuais ; https://data.imf.org/en/datasets/IMF%3AWP_GFA/IMF%3AGFA
