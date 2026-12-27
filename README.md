# Signal Desk
[香港繁體中文](README.zh-HK.md) · [Adrian Choy](https://github.com/adrianckc) · [SOC Investigation Portfolio](https://github.com/adrianckc/SOC-Investigation-Portfolio)

**The advisory names version 2.4.1. Your inventory only says 2.4. Would you patch?** Try the same fictional advisory with three different inventory records. Signal Desk shows what to verify before recommending a patch or closing the case.

**Public edition** — This repository contains a bilingual offline demo, a historical benchmark and six recount tests. **The full v1.4.6 application is private.** The ZIP contains no live feeds, inventory importer or installer.

**[Download the offline demo](https://github.com/adrianckc/SignalDesk-Public/archive/refs/heads/main.zip)** · Extract the ZIP and open `demo.html` in your browser. No account, packages or network access required after download. Switch between English and Traditional Chinese.

![Watermarked offline demonstration of a missing build](docs/demo-en.png)

## Public demo · One notice, three decisions

1. **Known build.** The inventory matches the fictional supplier notice. Ask the owner to plan an update and verify the result.
2. **Missing build.** A release family alone is ambiguous. Request the exact build before classifying the record.
3. **Patch claim.** A reported backport may preserve the version number. Seek independent installation evidence before closing the case.

The demo uses scripted examples. It cannot assess your devices or apply patches.

## Private application · v1.4.6

I built the full application with Python, FastAPI and SQLite. It runs locally and leaves decisions with the analyst.

- **Early warning.** Seven RSS news feeds complement 16 existing sources. Compare a headline with vendor notices and CVE records to spot conflicting claims or missing evidence.
- **Management News Check.** Look up a headline, CVE or supported article link. Review and export an editable reply in English or Traditional Chinese. The tool never sends it.
- **Inventory review.** Compare authorised software records with version ranges and check the evidence for a reported fix. Eight modules cover certificates, software lifecycle, IP and DNS, network devices, internet exposure, Wi-Fi, SBOMs and compliance.
- **NVD page checks.** Signal Desk compares record counts and page boundaries as it reads the National Vulnerability Database (NVD). It checks for duplicate IDs and retries inconsistent downloads. If the data still disagree, the last verified records and sync position stay intact.

### Local validation · 27 December 2026

Starting with an empty database, the Windows build synced **23 of 23 sources** and indexed **137,401 distinct CVEs**. It passed **251 automated tests**. The count describes public vulnerability records. Confirming exposure requires evidence from the affected environment.

**How did I check for gaps?** I fetched NVD records for the same 90-day modification window twice, using page sizes of 2,000 and 1,997 to shift the boundaries. Both reads returned 57 pages with the same **112,342 distinct CVE IDs** in the same order, identical modification times and no unexpected duplicates. This count covers only the NVD window.

The upstream total stayed stable during the live check. All **11 separate simulations** passed, including changes to the total, duplicate records across pages and resuming an interrupted download.

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/adrianckc/SignalDesk-Public/main/docs/v1.4.6-validation-mobile.png">
  <img src="docs/v1.4.6-validation.png" width="640" alt="Adrian Choy · Private v1.4.6 local results, 23 sources, 251 tests and 137,401 distinct CVEs">
</picture>

The six public tests below check the earlier bulletin counts. The private test suite is separate.

## Historical benchmark · v1.3.1 versus v1.3.2

I compared the same 392 Hong Kong bulletins on 26 December 2026. The later version recognised more product sections, platform-specific builds and release branches.

| Source | Notices | v1.3.1 | v1.3.2 | Still needs review |
|---|---:|---:|---:|---:|
| HKCERT | 197 | 18 | 140 | 57 |
| GovCERT.HK | 195 | 41 | 143 | 52 |
| **Total** | **392** | **59 (15.1%)** | **283 (72.2%)** | **109** |

A notice counts once if at least one product has an explicit version range the application can compare. A multi-product notice can be partly covered. This measures bulletin coverage only. It cannot establish detection accuracy, remediation success or the number of vulnerable assets.

### Recount the observations

Run with Python 3.10 or later from the extracted directory.

```sh
python coverage.py
python -m unittest discover -s tests -v
```

[Method and limitations](docs/method.md) · [Paired observations](observations.csv) · [Security and scope](SECURITY.md)

## Use and licensing

The source connectors, matching engine, live data store, installers and internal test materials remain private. The public edition is for portfolio review. No software licence is granted. [Contact Adrian Choy](https://github.com/adrianckc) about licensing or commercial use.

© 2026 Adrian Choy. All rights reserved. [Use and attribution](NOTICE.md).
