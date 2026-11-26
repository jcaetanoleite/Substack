# The Real Price of a Real — fiscal replication
Research branch, 2026-11-26. Partial reconstruction of IMF Brazil Article IV 2026, Annex V and Box 7; local projections and recursive SVARs testing claims in Levy Public Policy Brief 160.
This branch is the initial code deposit. The accompanying V2 downloadable replication archive contains the frozen data, full Python estimation/bootstrap suite, independent R implementation, figures, results, revised manuscript and detailed provenance. The branch is not yet a byte-for-byte mirror of that archive.
## Running the initial GitHub pipeline
Run from this directory. Python: pip install numpy pandas scipy requests; python python/download.py; python python/qpm.py. R: install.packages(c("sandwich","vars")); Rscript R/empirical.R.
The live downloader retrieves current vintages, not the frozen V2 vintage. R is supplied for independent verification, not tested in the ChatGPT execution environment. No causal claims follow from the LP or recursive timing assumptions alone. QPM missing parameters are closure assumptions, not IMF calibration; exact replication of Box 7 remains incomplete. No numerical fitting to the IMF response magnitudes.
Sources: https://www.levyinstitute.org/wp-content/uploads/2026/11/ppb_160-1.pdf ; IMF Country Report 26/191, Annex V; FRED/OECD and BCB SGS.
