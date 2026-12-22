# 機械工程研究技能集

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

本專案包含六個適用於熱傳、流體力學和熱系統設計的 AI 技能，可用於設計實驗、審查 CFD 模型、分析測量資料、製作科研圖表和核對論文證據。研究者提出科學問題，獨立檢驗結果，並對結論負責。

[快速安裝](#快速安裝) · [試用範例](#試用範例) · [選擇技能](#選擇技能) · [投稿前檢查](#投稿前檢查) · [工作流程指令](#工作流程指令)

## 試用範例

**問題明確時，可以直接分析。** 下面的模擬案例只需手算即可核對。

> 一張結霜平板的影像中，板面區域有 1,000 個像素。模型漏掉了 60 個結霜像素，同時把 60 個無霜像素誤判為結霜。預測的結霜覆蓋率與實測值完全一致。這能說明分割準確嗎？請給出計算過程。

兩類誤差在計算覆蓋率時相互抵消，覆蓋率絕對誤差為 |60 − 60| / 1,000 = **0**。但分類錯誤的像素佔 (60 + 60) / 1,000 = **12%**。要判斷霜層分佈，還需分別檢查漏檢和誤檢的位置。若研究目標是統計冰晶數量或測量尺寸，則需要用逐個標註的冰晶單獨驗證這些指標。

**問題較寬泛時，先明確研究設計。** 例如，向主技能提出以下要求。

> 廣泛回顧池沸騰文獻，用表格總結主要發現。

第一輪會詢問文獻回顧要協助你做什麼決策、需要從每篇論文中擷取哪些資訊、每一列代表什麼，以及是否優先關注某些研究團隊、作者、年份或出版機構。後續問題根據你的回答調整。

如果目標是設計池沸騰實驗平台，可以考慮每套裝置佔一列，以下各項分別設欄。

| 類別 | 擷取項目 |
| --- | --- |
| 證據來源 | 論文、頁碼或圖號，以及經核實描述同一裝置的補充材料或學位論文 |
| 加熱器 | 有效加熱面尺寸及單位、類型、材料、安裝方向 |
| 操作條件 | 工作流體、壓力、過冷度或飽和條件 |
| 測溫 | 感測器類型及位置、表面溫度推算方法、論文報告的不確定度 |

熱電偶是感測器，利用埋入式測點外推表面溫度是推算方法。分欄記錄兩者便於比較不同裝置。應區分「未提供」「無法獲取來源」和「不同來源描述有衝突」。

訪談**最多三輪**，每輪先提問，等你回答後再繼續。設計明確後可提前結束。隨後，AI 彙總具體方案，接受修訂，等你**明確確認**後才開始檢索或分析。確認不計入三輪問答。研究目的仍不明確時，由你決定下一步。[訪談指南](skills/mechanical-engineering-research/references/human-directed-research.md)還提供資料分析、繪圖和寫作範例。

## 快速安裝

外掛名為 `thermal-fluid-research-workflow`，主技能名為 `mechanical-engineering-research`。選擇一種安裝方式即可。

### OpenAI Codex

複製此儲存庫並在 Codex 中開啟儲存庫根目錄。

```bash
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
cd mechanical-engineering-research-skill
```

輸入 `$` 並選擇 `mechanical-engineering-research`，或在請求中直接寫明技能名稱。若要在自己的專案中使用，可讓 `$skill-installer` 從本儲存庫的 `skills/` 目錄安裝六個技能，或按需安裝其中一個。手動安裝時，請將[完整技能資料夾](skills/)複製到專案的 `.agents/skills/` 目錄。儲存庫內的[轉接檔](.agents/skills/)依賴相對路徑，單獨複製無法包含完整指南。詳見 [Codex 技能文件](https://developers.openai.com/codex/skills/)。

### Claude Code

複製後，從儲存庫的上層目錄執行以下指令，在[這次工作階段](https://code.claude.com/docs/en/cli-reference)中載入外掛。

```bash
claude --plugin-dir ./mechanical-engineering-research-skill
```

例如，可用 `/thermal-fluid-research-workflow:me-cfd-review` 審查 CFD 算例。其他環境請參閱[相容性說明](docs/HARNESS_COMPATIBILITY.md)、[Antigravity](docs/ANTIGRAVITY.md) 和 [MorphMind](docs/MORPHMIND.md)。

更新前先儲存本機修改。在乾淨的儲存庫根目錄執行 `git pull --ff-only`，另行複製的技能需單獨更新。用 `git rev-parse HEAD` 記錄版本，並檢查實際載入的副本。

## 選擇技能

| 技能 | 適用任務 |
| --- | --- |
| [mechanical-engineering-research](skills/mechanical-engineering-research/SKILL.md) | 研究設計、文獻比較、跨領域分析、投稿前技術審查 |
| [thermal-fluid-analysis](skills/thermal-fluid-analysis/SKILL.md) | 守恆關係、關聯式適用範圍、實驗不確定度、CFD 驗證和設計權衡 |
| [research-data-analysis](skills/research-data-analysis/SKILL.md) | 實驗設計、可重現的資料處理、繪圖和機器學習評估 |
| [research-schematic-design](skills/research-schematic-design/SKILL.md) | 可編輯的實驗裝置圖、機理圖和圖文摘要 |
| [research-result-verification](skills/research-result-verification/SKILL.md) | 核對原始結果、標定、單位和受影響的論文數據。 |
| [research-slide-design](skills/research-slide-design/SKILL.md) | 學術報告、海報、投影片和講稿 |

主技能和兩個分析技能均支援研究訪談。實際能使用的工具和資料取決於執行環境及授權。配套的 [Scientific Writing Skills](https://github.com/hanhuark/scientific-writing-skills) 提供文獻綜合、論文潤色、作者訪談式修改、研究計畫申請和審稿回覆支援。研究訪談可單獨執行。舊版寫作指令請查閱[遷移指南](https://github.com/hanhuark/scientific-writing-skills/blob/main/docs/MIGRATION.md)。

## 研究者的職責

1. **決定研究方向。** 研究目的、核心概念和假設由研究者確定。探索性研究可以從開放問題出發。研究者決定是否採納 AI 提出的比較方案或解釋。
2. **獨立判斷結果。** 研究者應能解釋方法、識別失效條件並為結論提供依據。進入陌生領域時，可先借助教材、原始論文和可手算的例題學習。多個 AI 得出一致答案仍需獨立驗證。

文獻表格應能追溯到出處，計算應能核對輸入和單位，圖表應能追溯到資料和指令碼。區分已經完成的檢驗與仍待核實的事項。詳見[流程圖](README.md#workflow)和[可編輯原始檔](assets/workflow.mmd)。

## 投稿前檢查

> 對照分析指令碼、原始資料表、圖表和擬釋出的資料集審查論文。優先列出可能改變結論的問題，說明位置、受影響的結論及解決問題所需的證據。保留原稿不變。

[投稿前技術審查](skills/mechanical-engineering-research/references/presubmission-technical-audit.md)涵蓋幾何尺寸、校正、能量平衡、模型輸出、跨儀器時間關係、轉變判據、資料釋出和創新性等。每項註明「已通過」「待核實」或「不適用」。例如：

- [影像測量](skills/mechanical-engineering-research/references/model-verification-and-ml-credibility.md)需區分影像裁剪範圍、物理測量區域和各指標的有效像素，並追溯訓練與測試影像來自哪些實驗。
- [聲發射分析](skills/mechanical-engineering-research/references/acoustic-emission-sensing.md)應先檢查資料擷取系統的死時間、連續波形及獨立的起始判據，再解釋撞擊率趨於平穩的現象。
- [校正更正](skills/mechanical-engineering-research/references/result-change-and-construct-audit.md)後應從原始資料重新計算，並核對所有受影響的圖表和結論。

可使用[證據清單](skills/mechanical-engineering-research/assets/templates/claim-evidence-ledger.csv)和[重現性範本](skills/mechanical-engineering-research/assets/templates/reproducibility-manifest.json)。對外分享前請核對[資料權限](skills/mechanical-engineering-research/references/data-provenance-and-release.md)。

## 工作流程指令

| 指令 | 用途 |
| --- | --- |
| [me-experiment-plan](commands/me-experiment-plan.md) | 實驗設計、測量與安全檢查 |
| [me-correlation-check](commands/me-correlation-check.md) | 關聯式、無因次數及適用範圍 |
| [me-cfd-review](commands/me-cfd-review.md) | 邊界條件、網格、收斂與驗證 |
| [me-data-analysis](commands/me-data-analysis.md) | 基準操作條件、資料處理和繪圖 |
| [me-code-sanity](commands/me-code-sanity.md) | 快速檢查單位、資料洩漏與物理合理性 |
| [me-code-review](commands/me-code-review.md) | 程式碼結構、可重現性、測試與釋出準備 |
| [me-build-schematic](commands/me-build-schematic.md) | 可編輯科研示意圖 |
| [me-build-slides](commands/me-build-slides.md) | 學術簡報與講稿 |

## 驗證與引用

在儲存庫根目錄執行以下指令。

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

[持續整合](.github/workflows/validate.yml)執行第一條指令，檢查儲存庫結構、連結、配置及評估場景的格式。第二條指令測試審查指令碼。[對話測試](tests/thermal-fluid-evals/README.md)需另外執行。通過軟體檢查仍須另行驗證研究結果。

[範例](examples/showcase/README.md) · [更新日誌](CHANGELOG.md) · [貢獻指南](CONTRIBUTING.md) · [引用資訊](CITATION.cff) · [MIT 許可證](LICENSE)
