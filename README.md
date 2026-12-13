# 全民防災準備生存模擬器 / Public & Family Disaster Preparedness Simulator

## 專案目的 | Educational purpose

這是一款雙語、零個資的家庭防災教育工具。玩家在五天情境模擬前，從 50 項物資中挑選恰好 10 項，並依家庭組成學習準備避難包、災時應變與撤離。內容為教育用途，實際行動應遵守地方政府與消防單位最新指示。

This bilingual, privacy-friendly learning tool helps households practice emergency-kit planning and safe decisions through a five-day scenario. Players select exactly ten items from a 50-item dataset and receive a personalized learning review. It is educational material; follow current instructions from local authorities and fire services during real emergencies.

Five local ending illustrations cover death, two general-adult outcomes, senior households, and student households. When HP reaches zero, the result screen uses `death_ending.jpg`; a built-in SVG scene appears if an image fails to load. Ending copy, replay, the survival journal, and the gap analysis switch languages live.

## 遊戲機制 | Game mechanics

- 選擇一般成人、長者或學童家庭，從 50 項資料選 10 項物資。
- 五天生存循環：第一天主災害、第二至四天隨機災後事件（不重複）、第五天緊急撤離。初始生命值 10。
- 依家庭組成檢查長者與學童的特殊需求；結局提供逐日紀錄與物資缺口分析。
- 地震、颱風淹水、火災、停水、停電、受困、土石流警戒、救援隊經過與撤離均以本地 SVG 場景繪製，無外部圖片依賴。
- `static/images/endings/` 提供五種結局插畫：死亡、一般成人（兩款）、長者家庭與學童家庭。生命值歸零時會顯示 `death_ending.jpg`；圖片載入失敗時會切換至內建 SVG 場景。
- 結局插畫會依家庭組成與生存狀態選擇；結局標題、說明、重玩按鈕、逐日紀錄與缺口分析均支援即時中英文切換。

## 本機啟動 | Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

瀏覽 `http://127.0.0.1:5000`。啟動時不會收集姓名、聯絡資料或遊戲歷程。

## 部署至 Render | Deploy to Render

1. 將此資料夾推送至 GitHub repository。
2. 在 Render 選擇 **New + → Blueprint**，連接該 repository。
3. Render 會讀取 `render.yaml`，以 `pip install -r requirements.txt` 建置並用 `gunicorn app:app` 啟動。
4. 部署完成後開啟 Render 提供的網址；可用 `/healthz` 確認服務狀態。

## 資料與來源 | Data and references

50 項物資依專題提供資料表整理，名稱及分類保留其繁體中文欄位，並附英文介面翻譯。防災知識參考臺北市防災資訊網與內政部消防署公開衛教資料；遊戲中的生命值屬情境化教學機制，並非醫療或災害風險評估。

The item list is adapted from the project-provided dataset. Guidance is informed by public preparedness materials from Taiwan's National Fire Agency and Taipei Disaster Learning Center. Game health points are illustrative and are not a medical or hazard-risk assessment.

Handbook reference: [Taipei Disaster Learning Center](https://www.disasterlearning.gov.taipei/tw/Knowledge/ugC_Knowledge_Catalog.aspx)
