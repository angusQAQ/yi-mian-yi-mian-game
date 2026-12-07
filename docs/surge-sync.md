# 網站同步更新與課堂使用

## 兩個固定入口

- [GitHub Pages 遊戲](https://angusqaq.github.io/yi-mian-yi-mian-game/)
- [Surge 遊戲](https://angusqaq-yi-mian-yi-mian.surge.sh/)

兩個網址發布同一個 GitHub 專案的 `main` 分支。網址不需要因每次更新而更換；能否長期使用，仍取決於帳戶、儲存庫及託管服務持續有效。兩個平台各自部署，因此完成時間可能相差數分鐘。

## 日後如何更新

1. 修改遊戲程式、題目或插圖，先預覽並確認內容正確。
2. 將修改提交並推送至 GitHub 的 `main` 分支；透過網頁編輯並提交至 `main`，也會觸發更新。
3. 開啟儲存庫的 [Actions 頁面](https://github.com/angusQAQ/yi-mian-yi-mian-game/actions)，確認 `Deploy Surge` 及 GitHub Pages 的部署均成功完成。
4. 分別開啟兩個網址，重新整理頁面，確認最新內容已顯示。

只修改 GitHub 的其他分支，不會更新正式網站。合併至 `main` 後，才會觸發同步部署。請以 GitHub 原始碼為唯一更新來源，避免另行修改 Surge 而造成版本差異。

Surge 工作流程會檢查網站的 `deployment.json`，確認發布的提交版本與此次 GitHub 提交一致。如部署失敗，可在 Actions 查看錯誤，修正後重新執行該工作流程。即使其中一個平台部署失敗，另一個平台仍可能已完成更新，應確認兩項部署皆成功。

下載過的離線 HTML 不會自動更新。需要新版本時，須重新製作並下載離線檔案。

## Surge 登入與憑證

本次設定已使用有效的 Surge 登入，無須重新登入。GitHub Actions 使用儲存庫的 `SURGE_TOKEN` Secret；憑證僅授權發布本遊戲的 Surge 網域，不寫入原始碼。

如果日後本機需要重新登入，可在已安裝 Node.js 的電腦終端機執行：

```sh
npx --yes surge@0.58.1 login
```

依畫面輸入 Surge 帳戶資料。請直接在終端機輸入密碼，不要把密碼或部署憑證貼在 README、Issue 或聊天訊息中。新帳戶若收到電郵驗證通知，須完成驗證，網站才能持續提供服務。

如果 Actions 顯示憑證失效，先登入 Surge，再建立限定此網站的憑證：

```sh
npx --yes surge@0.58.1 tokens add --domain angusqaq-yi-mian-yi-mian.surge.sh -m "yi-mian GitHub Actions"
```

將新憑證填入 GitHub 儲存庫的「Settings → Secrets and variables → Actions → SURGE_TOKEN」，然後重新執行 `Deploy Surge`。不要以一般 Repository Variable 保存憑證。

詳細說明可參閱 [Surge 官方自動部署文件](https://surge.sh/docs/cli/automation)。

## 課堂教學流程

建議每次安排兩位學生在電子白板前操作，其餘學生觀察、預測及說明原因。

| 環節 | 時間 | 教學活動 |
| --- | --- | --- |
| 圖像引入 | 兩分鐘 | 教師展示「媽媽一面聽音樂，一面掃地」，請學生說出人物及兩個動作，指出兩件事在同一時間進行。 |
| 看圖判斷 | 四分鐘 | 兩位學生輪流作答。全班先預測，再根據答案圖片解釋兩個動作能否同時進行。 |
| 補上主語 | 兩分鐘 | 利用「一面唱歌，一面跳舞」等題目，追問「誰在做？」，請學生補上人物並說出完整句子。 |
| 競賽造句 | 三分鐘 | 說明左右兩區的操作方式。倒數三秒後，兩位學生在六十秒內選詞造句；完整合理的句子可得分。 |
| 賽後回顧 | 四分鐘 | 點選合理及不合理的句子，配合圖片討論。請學生保留一個動作，更換另一個動作，口頭修正句子。 |
| 個人練習 | 兩分鐘 | 每位學生說出或寫出一個完整合理的句子，再檢查人物、兩個「一面」及動作關係。 |

主語題以沒有前文提示的獨立完整句子為練習情境。講解時，應區分「沒有說明誰在做」與「兩個動作不能同時進行」，避免將兩種問題混為一談。

更多玩法、計分規則及實際截圖，請參閱[專案 README](../README.md)。
