# Rebuilding and checking the supplement

The Markdown sections in `docs/` are the primary editable source for the derived `supplementary.pdf`. The generated PDF contains S1-S11, the formatted tables and Figures S1-S2. Tables S16-S24 are electronic CSV tables; their descriptions and file links are included in S9.

## PDF build

Requirements: Python 3.10+, Pandoc and Tectonic. Pandoc converts Markdown and mathematical notation to LaTeX; Tectonic compiles the result. The build uses the existing vector PDF figures. No scientific calculation is performed.

From the repository root:

```powershell
python -B reproducibility/build_pdf.py
```

The default uses cached TeX resources. On initial setup, allow Tectonic to download missing standard resources:

```powershell
python -B reproducibility/build_pdf.py --allow-downloads
```

Use `--pandoc PATH` and `--tectonic PATH` if the executables are not on PATH. The optional `TECTONIC_CACHE_DIR` environment variable selects a TeX resource cache. Generated LaTeX and all compilation intermediates stay in a temporary directory and are not maintained in the repository. Edit the Markdown sources and rebuild the PDF.

## Table and integrity checks

Python's standard library is sufficient:

```powershell
python -B reproducibility/check_supplement.py
```

The check verifies section/table/figure numbering, local links, protected scientific-file hashes, original epsilon attainment, the distinction between 135-run and 27-domain summaries, and the cycling table's official selected IDs and component sums. It does not rerun searches, fit models, call OSRM or recertify routes. `INVENTORY.json` records the publication files and protected-source identities. For portable checks, these inventory hashes normalize CRLF to LF in CSV, JSON and Python files; binary figure hashes use their original bytes. This does not change any file or the original E1 manifests. The cycling source reconstruction separately retains its original raw-byte identity checks. A visual check of the rebuilt PDF remains necessary after layout changes.

The PDF build was validated with Pandoc 3.11 and Tectonic 0.17.0; the table checks used Python 3.12.2. The two original figure PDFs are included without alteration.

## Recorded computational provenance

[Section S8](../docs/S08-search-effort.md) gives the preprocessing fingerprint, immutable routing-image and PBF identities, and recorded dependency versions. The underlying computational records are `outputs/rates/delivery/environment-packages.txt`, `.venv/pyvenv.cfg`, `docs/scientific-final/ENVIRONMENT_VALIDATION.json`, dataset `READY.json` bindings and the archived `barcelona-driving.osrm.timestamp` fingerprint. These source records belong to the original computational project and are not duplicated here. The routing executable's semantic version and the Barcelona extract's exact date were not verified. The recorded environment must not be attributed automatically to the original fitting machine or every historical run. `INVENTORY.json` preserves the same qualifications in structured form.

## Physical accounting reconstruction

The [cycling decomposition procedure](cycling-decomposition/README.md) additionally requires the complete authorized E1 physical archives and `ijson`. Those large local resources are not included here. The original source-reconstruction report remains available in that directory, separately from the publication build and table checks.
