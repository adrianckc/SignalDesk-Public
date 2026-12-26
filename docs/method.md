# Paired bulletin benchmark

The input is a frozen collection from HKCERT and GovCERT.HK for the 90 calendar days ending 26 December 2026 (Hong Kong time). The original export contained 392 distinct notice URLs. The public CSV replaces each URL with a source-local ordinal and retains only two observed flags. Each pair describes one notice in that snapshot. IDs have no meaning outside the file.

- 1 means at least one explicit product and comparable version interval was recognised.
- 0 covers all other cases, including release labels without a usable interval.
- 59 stayed covered, 224 gained coverage, 0 lost coverage and 109 stayed outside direct coverage.
- The change was 57.1 percentage points after rounding. Both denominators are 392.

The script checks the schema and recomputes these totals. Replaying the private extraction process requires the original evidence and private engine. This sample has no independent ground-truth labels for affected systems. A notice-level count weights a single product and a suite equally.

公開資料每行代表同一份公告在兩版的結果。編號只在各來源內有效。程式可重算統計，無法由這份 CSV 重新執行私人配對或判定某部主機是否受影響。
