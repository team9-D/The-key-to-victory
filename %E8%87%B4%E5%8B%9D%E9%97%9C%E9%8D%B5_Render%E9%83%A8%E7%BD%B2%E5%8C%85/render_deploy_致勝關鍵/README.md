# 致勝關鍵｜森林桌遊

這是一個由 Flask 提供入口、以 HTML/CSS/JavaScript 實作的瀏覽器桌遊。Render 部署時使用 Gunicorn 啟動 Flask。

## 專案檔案

- `app.py`：Flask 入口，包含名為 `app` 的 Flask 物件，並在 `/` 提供遊戲頁面。
- `index.html`：遊戲本體（前端）。
- `requirements.txt`：Python 相依套件，包含 Flask 與 Gunicorn。

## 本機執行

需要 Python 3.9 或更新版本。

```bash
python -m venv .venv
```

啟用虛擬環境：

- Windows PowerShell：`\.venv\Scripts\Activate.ps1`
- macOS/Linux：`source .venv/bin/activate`

安裝套件並啟動：

```bash
pip install -r requirements.txt
gunicorn app:app
```

開啟 `http://127.0.0.1:8000`。若要使用 Flask 開發伺服器，也可執行 `python app.py`，並開啟 `http://127.0.0.1:5000`。

## 部署到 Render

1. 將此資料夾內的三個檔案（`app.py`、`index.html`、`requirements.txt`，以及 README）上傳至 GitHub repository 根目錄。
2. Render Dashboard 選 **New → Web Service**，連接該 GitHub repository。
3. 設定：
   - **Runtime / Language**：Python
   - **Build Command**：`pip install -r requirements.txt`
   - **Start Command**：`gunicorn app:app`
4. 建立 Web Service 並等待部署完成。Render 會提供 `onrender.com` 網址。

## 部署檢查

- `app.py` 匯出 Flask 物件名稱為 `app`。
- Gunicorn 啟動目標為 `app:app`（模組 `app.py` 中的物件 `app`）。
- 根路由 `/` 會回傳 `index.html`。
- HTML 遊戲使用內嵌前端資源，Flask 不需要額外的前端 build step。
