# 多 AI 辦公室 — GitHub 範本包

結論：GitHub 當專案的家，GPT／Claude／Gemini／Meta麻糬都只是來上班的員工。
API 版是全新角色也沒關係，因為脈絡、進度、任務都在 repo 裡，派工時附上即可。

## 每個專案一個 repo，固定三件套
| 檔案 | 用途 | 誰更新 |
|---|---|---|
| `AGENTS.md` | 專案背景、共同規則、禁止事項 | 你或總管，少改 |
| `STATUS.md` | 目前進度、卡在哪、下一步 | 每次交件必更新 |
| GitHub Issues | 任務卡，一卡一件事 | 總管開卡，執行者回報 |

## 辦公室忙／等／閒怎麼算（不用猜）
| 狀態 | GitHub 依據 |
|---|---|
| 忙 | Issue 有 `status:doing` 標籤，且最近有 commit／PR／留言 |
| 等 | Issue 有 `status:waiting`，或 PR 等你 review |
| 閒 | 沒有進行中的 Issue |
| 異常 | Actions 失敗，或 `status:doing` 超過約定時間沒動靜 |

邊界：GitHub 看得到「成果」，看不到「正在想」。
所以規則只有一條：**工作要落地才算數**——commit、開 PR、或更新 Issue／STATUS.md。
網頁版 GPT 裡還沒落地的內容，辦公室看不到，這點不會因為串 API 改變。

## 標籤（每個 repo 建一次）
- 負責人：`agent:gpt`、`agent:claude`、`agent:gemini`、`agent:mochi`
- 狀態：`status:todo`、`status:doing`、`status:waiting`、`status:review`、`status:done`
- 同一 AI 可同時有多張 `status:doing` 卡＝部門制，辦公室總數算任務數、不算人數。
  建議設同時上限（例：GPT 最多 3 張 doing），多的排隊，避免用量爆掉。

## 派工流程
1. 總管讀 `AGENTS.md`＋`STATUS.md`，開 Issue 寫清目標、驗收標準、負責人標籤。
2. 執行者在自己的分支工作（`agent/gpt/issue-12` 這種命名），不直接改 main。
3. 交件＝開 PR＋更新 `STATUS.md`，Issue 改 `status:review`。
4. 你或總管 review 後合併，Issue 關閉。金鑰、密碼永遠不進 repo。

## 現有網頁版專案怎麼搬（每個專案約 10 分鐘）
1. 在 ChatGPT／Claude／Gemini 專案裡請它輸出：專案目標、已定案的決定、目前進度、下一步、重要檔案清單。
2. 把輸出貼進新 repo 的 `AGENTS.md`（背景與規則）與 `STATUS.md`（進度與下一步）。
3. 未完成事項逐項開 Issue，貼負責人標籤。
4. 之後新任務由總管派工，舊對話就當封存，不必再回去翻。

## 下一步二選一
- 專案已在 GitHub：連接 GitHub、選開放哪些 repo，我直接讀現況建辦公室。
- 還沒搬：先挑一個專案用這包範本試搬，跑順了再搬其他的。
