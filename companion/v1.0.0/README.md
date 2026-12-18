# Documentary-condition register for KPI conformance — version 1.0.0

Meshaal Obaid Mouawad, 2026. This companion dataset records the historical 32-case assessment across eight software projects. The two forms agreed on a numerical point for 11 cases, both withheld a point for 20, and differed in resolution for one. Codes describe conditions recorded in the assessments and can overlap.

The four original files come from the C21 Harvard Dataverse addendum inside the [C29 evidence archive](https://github.com/Meshaal-Mouawad/LEAP-Paper5-KPI-Conformance/blob/51ca9431bdd879cc86a5065463b62f6c9e5deabc/evidence/LEAP_Paper5_C29_Verified_Evidence.zip). They comprise the case register, codebook, JSON summary and Python reconstruction script. The separate controlled evaluation of 36 inputs is documented in the manuscript supplements.

## Reproduction

1. Download this folder and run `sha256sum -c SHA256SUMS.txt` from it. Preserve original line endings.
2. In a separate working directory, place the Python script alongside `reference_A_completed.csv`, `reference_B_completed.csv` and `Documentary_Case_Materials.zip` from the [core replication materials](https://doi.org/10.7910/DVN/W2RJ51). Keep the case archive zipped.
3. Run `python3 reconstruct_documentary_condition_register.py` using the standard library. Compare the regenerated register CSV and summary JSON with the supplied files. The codebook is a separate reference file.

The companion Dataverse deposit 10.7910/DVN/4Q8BFP was in review on 18 December 2026. This GitHub version provides direct access to the archived files.
