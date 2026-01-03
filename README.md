# Koyeb WebDAV 代理部署指南

## 📦 已準備的檔案

- `app.py` - WebDAV 代理服務器
- `requirements.txt` - Python 依賴
- `Dockerfile` - Docker 配置

## 🚀 部署到 Koyeb

### 方法 1：從 GitHub 部署（推薦）

#### 步驟 1：上傳到 GitHub
```bash
cd d:\data_box雲儲計畫\koyeb
git init
git add .
git commit -m "WebDAV Proxy for Koyeb"
git branch -M main
git remote add origin https://github.com/你的用戶名/webdav-proxy-koyeb.git
git push -u origin main
```

#### 步驟 2：在 Koyeb 創建服務
1. 在 Koyeb 控制台點擊 **"Create Service"**
2. 選擇 **"GitHub"**
3. 連接您的 GitHub 帳號
4. 選擇 `webdav-proxy-koyeb` repository
5. 配置：
   - **Name**: `webdav-proxy`
   - **Region**: `Tokyo` (東京，速度最快)
   - **Instance**: `Nano (512MB)` - 免費
   - **Port**: `8000`
   - **Build**: 自動偵測 Dockerfile
6. 點擊 **"Deploy"**

### 方法 2：從 Docker Hub 部署

如果您不想用 GitHub，可以：
1. 先在本地建立 Docker image
2. 推送到 Docker Hub
3. 在 Koyeb 選擇 "Docker" 部署

### 方法 3：直接上傳（最簡單，但不推薦）

Koyeb 不支援直接上傳檔案，建議使用方法 1。

## ✅ 部署完成後

您會獲得一個 URL，例如：
```
https://webdav-proxy-你的ID.koyeb.app
```

## 🧪 測試代理

訪問：
```
https://webdav-proxy-你的ID.koyeb.app
```

應該會看到：
```
Koyeb WebDAV Proxy Ready
```

## 🔧 修改前端配置

編輯 `d:\data_box雲儲計畫\ui\js\webdav-client.js`：

找到這一行：
```javascript
const workerProxy = 'https://webdav-proxy.lonlontwo0420.workers.dev/?url=';
```

改為：
```javascript
const workerProxy = 'https://webdav-proxy-你的ID.koyeb.app/?url=';
```

然後重新部署到 Cloudflare Pages：
```bash
cd d:\data_box雲儲計畫
wrangler pages deploy . --project-name=data-box-cloud
```

## 🎯 完成！

現在您的架構是：
- 前端 UI：Cloudflare Pages
- WebDAV 代理：Koyeb
- 資料庫：Firebase
- 雲端儲存：InfiniCLOUD

## ⚠️ 注意事項

### Koyeb 免費版限制
- 2 個服務
- 512 MB RAM
- 100 GB 流量/月

對於 WebDAV 代理來說，這些限制完全夠用。

### 如果遇到問題

1. **部署失敗**：檢查 Dockerfile 和 requirements.txt
2. **無法連接**：確認 Port 設定為 8000
3. **405 錯誤**：檢查 app.py 的 methods 列表

## 📞 需要幫助？

如果部署過程中遇到任何問題，請告訴我！
