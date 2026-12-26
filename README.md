# Signal Desk
[香港繁體中文](README.zh-HK.md) · [Adrian Choy](https://github.com/adrianckc) · [SOC Investigation Portfolio](https://github.com/adrianckc/SOC-Investigation-Portfolio)

**How do you prioritise a patch when the inventory gives only a release family?** I built Signal Desk to bring public security advisories and authorised software records into one local review. A matching product name can be a useful lead. An analyst still needs evidence about the installed build, platform and patches.

**[Download the offline demo](https://github.com/adrianckc/SignalDesk-Public/archive/refs/heads/main.zip)** · Extract the ZIP and open `demo.html` in your browser. No account, packages or network access required after download. Switch between English and Traditional Chinese.

![Watermarked offline demonstration of a missing build](docs/demo-en.png)

## One notice, three decisions

1. **Known build.** The inventory matches the fictional supplier notice. Ask the owner to plan an update and verify the result.
2. **Missing build.** A release family alone is ambiguous. Request the exact build before classifying the record.
3. **Patch claim.** A reported backport may preserve the version number. Seek independent installation evidence before closing the case.

These three examples are scripted with fictional data. They do not process real assets. The full private application uses Python, FastAPI and SQLite to collect public intelligence from 16 sources, compare local inventory and prepare bilingual reports for human review. No automatic remediation. No evidence of enterprise deployment is claimed.

## What improved between versions?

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

The private v1.3.2 source package passed 108 automated tests locally on Windows. This public edition includes a standalone demonstration and six independent recount tests. The source connectors, matching engine, live data store, installers and internal test materials remain private.

© 2026 Adrian Choy. All rights reserved. [Use and attribution](NOTICE.md).
