# 在臺外國學位生資料探索

[開啟互動網站](https://fritzcoding.github.io/taiwan-student-data-explorer/)

資料來源：[教育部114學年度表116-4原始Excel](https://stats.moe.gov.tw/files/detail/114/114_116-4.xlsx)。`source_114_116-4.csv` 是原始Excel第一張工作表用 LibreOffice 匯出為 UTF-8 的快照。請保留原始檔。

## 重現完整處理

使用 Python 3 標準函式庫，在此目錄執行 `python build_site_data.py`。腳本先執行 `preprocess.py`，產出 `school_country.csv` 和 `audit.json`，再將資料寫入 `data.js`。以瀏覽器開啟 `index.html`；不需要 Python 伺服器、付費Excel或安裝套件。

Python檢查15個統計欄位，逐校核對132個小計、全國總數60,289，以及學制與性別合計，並檢查重複鍵與負數。網站中「逐步處理」按鈕是在瀏覽器中以JavaScript對原表四列真實樣本執行的示範，並非在GitHub Pages上執行Python；完整資料處理使用上述Python命令。

每筆處理結果代表一個校院與國別。全臺比較包含選定學校；沒有明細不推定為零。原始資料為單一學年度正式修讀學位的外國學生，不涵蓋所有境外生，不能推論原因或入學機率。
