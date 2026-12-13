# PC-000090 · Markarian 1434: a full-continuum photon deficit

The optimal upper-supply score is **−3405 mdex**. The default certificate also uses the fewest possible rectangles at that score: **3 × 417 = 1,251**. The checker reports a deficit of at least **0.000332552062 photons cm⁻² s⁻¹** in the specified rate-equivalent units.

Use only `submission/certificate.json` for the official submission. `scout/` preserves the 4 × 512 construction; `min-energy/` attains the same score with the fewest energy bins, 4 × 406. These are separate comparison certificates, not additional inputs to one run.

## Reproduce

Run from this directory with normal Python 3 (standard library only). Adjust `TASK` if needed.

```sh
TASK=../../hf_pc_tasks/tasks/PC-000090
python3 generate_certificate.py
python3 verify_optimality.py
python3 -B "$TASK/tests/verifier/check.py" submission | diff -u check_output.txt -
```

To reproduce the two comparisons as well:

```sh
for grid in scout min-energy; do
    python3 generate_certificate.py --grid "$grid"
    python3 -B "$TASK/tests/verifier/check.py" "$grid" | diff -u check_output.txt -
done
python3 verify_optimality.py --comparisons
```

The three official verdicts are identical. The independent verifier uses decimal arithmetic only to propose enclosures; integer inequalities prove them. Both programs refuse `-O` and `-OO`. See `Proof.md` for the analytic quadrature argument and `log.md` for reproduction details.

The photon comparison is conditional on the registered ObsID 3347 power-law model, aperture, flux bounds and case-B assumptions. It does not identify the missing ionizing source.
