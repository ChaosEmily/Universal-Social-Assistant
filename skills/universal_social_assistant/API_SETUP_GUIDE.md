# Google API 串接準備指南

若要啟動 **Universal Social Assistant** 的自動化功能，您需要準備一個 **Google Cloud Service Account Key (JSON 檔案)**。

> ℹ️ **目的說明**：此 API 設置的目的是為了將 Skill **產出的文章內容**，以及儲存在 **Google Drive 資料夾中的圖片 URL**，自動寫入指定的 **Google Sheet** 中。
>
> **若您不需要此自動化填表與配圖功能，則無需進行此設定。**

請依照以下步驟操作，全程約需 5-10 分鐘：

## 1. 建立 Google Cloud 專案
1. 前往 [Google Cloud Console](https://console.cloud.google.com/)。
2. 點擊左上角的專案選單，選擇 **"New Project" (新增專案)**。
3. 命名為 `Social-Assistant-Bot` (或您喜歡的名稱)，點擊 **Create**。

## 2. 啟用 API 服務
在您的專案儀表板中：
1. 點擊左側選單的 **"APIs & Services" > "Library"**。
2. 搜尋並啟用以下 **兩個** API：
   - **Google Sheets API**
   - **Google Drive API**

## 3. 建立服務帳號 (Service Account)
1. 前往 **"APIs & Services" > "Credentials"**。
2. 點擊上方 **"Create Credentials"** > **"Service Account"**。
3. 輸入名稱 (例如 `social-bot`)，點擊 **Create and Continue**。
4. (選填) 在 "Grant this service account access to project" 步驟，選擇 **"Editor"** 角色 (方便開發，或至少需要 API 存取權)。
5. 點擊 **Done**。

## 4. 下載金鑰 (JSON Key) **[關鍵步驟]**
1. 在 Credentials 列表中，點擊剛剛建立的 Service Account (類似 `social-bot@...iam.gserviceaccount.com`)。
2. 進入 **"Keys"** 分頁。
3. 點擊 **"Add Key"** > **"Create new key"**。
4. 選擇 **"JSON"**，點擊 **Create**。
5. **檔案會自動下載**。請將此檔案妥善保存。

## 5. 共用權限 (Grant Access) **[最常被遺忘的步驟]**
請打開您的目標 **Google Sheet** 和 **Google Drive 資料夾**，將它們「共用 (Share)」給 Service Account 的 Email 地址。

1. **複製 Email**: 回到 Google Cloud Console，複製 Service Account 的 Email (例如 `social-bot@project-id.iam.gserviceaccount.com`)。
2. **設定 Sheet 權限**:
   - 開啟您的品牌對應試算表 (URL 請填入 `config.json` 的 `target_sheet_url`)。
   - 點擊右上角 **Share (共用)**。
   - 貼上 Email，權限設為 **Editor (編輯者)**，點擊 **Send**。
3. **設定 Drive 資料夾權限**:
   - 前往您的品牌媒體資料夾 (URL 請填入 `config.json` 的 `google_drive_folder_url`)。
   - 點擊資料夾名稱旁的選單 > **Share (共用)**。
   - 貼上 Email，權限設為 **Viewer (檢視者)** (若需要上傳檔案則設為 Editor)，點擊 **Send**。

## 6. 提供檔案與配置
請將專案中的 `service_account_example.json` 複製並重新命名為 `service_account.json`。

> ⚠️ **注意**：接著請將您下載的 JSON 金鑰內容，**覆蓋 (Overwrite)** 到這個新的 `service_account.json` 中。
> (請勿直接修改 `service_account_example.json`，以免不小心將金鑰上傳到 GitHub)

## 7. 進階：如何替換金鑰 (Key Rotation)
本 Skill 支援靈活的金鑰配置，若您有多個專案或需要更換金鑰，不需修改程式碼，只需更新配置：

1.  **準備新金鑰**: 將新的 JSON 金鑰檔 (例如 `new_bot_key.json`) 放入專案目錄。
2.  **修改 Config**: 打開專案根目錄下的 `config.json`。
3.  **更新路徑**: 修改 `credentials_path` 欄位以指向新檔案。
    ```json
    {
      ...
      "credentials_path": "new_bot_key.json"
      ...
    }
    ```
4.  **生效**: 下次執行指令時，系統即會自動使用新的身分進行驗證。
