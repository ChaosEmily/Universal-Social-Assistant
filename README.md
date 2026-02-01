# Universal Social Assistant - 快速上手指南 🚀

歡迎使用 **Universal Social Assistant (通用社群貼文助手)**！這套工具能協助你透過 AI 為**任何品牌**快速生成社群貼文，並自動化處理雲端媒體配對與試算表登記。

## 🛠️ 第一步：事前準備

> 💡 **提示**：此步驟目的是為了將寫好的文案資料寫入 Google Sheet 並搭配圖片，之後便於使用 n8n 發布文章。**若您沒有這個需求，可以略過此步驟，直接使用生成功能。**

在使用之前，若需體驗完整自動化流程，請確保你已完成以下設定：

1. **環境要求**：請在 **Antigravity** IDE 中開啟此資料夾作為工作區。
2. **權限設定**：確保你的瀏覽器已登入 Google 帳號，且對目標「試算表」與「雲端資料夾」擁有**編輯權限**。
3. **完成配置**：
    *   **核心配置**：打開 `config.json`，設定試算表與雲端資料夾網址。
    *   **品牌配置**：打開 `brand_config.json`，設定你的**品牌名稱** (`brand_name`)，並指定對應的人設檔 (`persona_path`) 與風格檔 (`templates_path`)。

## � 系統需求 (System Requirements)

為了確保從 GitHub 下載後能順利運行，請確保您的環境符合以下規範：

*   **Code Agent**: 支援 **Antigravity** 或 **Copilot**。
*   **Node.js**: 最低版本 **v18.0.0** (已於 `package.json` 定義)。
*   **Operating System**: 支援 **Windows** 與 **Ubuntu**。
*   **Storage**: 支援任何硬碟配置 (本專案全數採用**相對路徑**)。

## �📝 第二步：如何啟動

初次使用，請先執行**安裝指令**以確保環境就緒：

> **`/setup`**
> (此指令會自動執行 `pip install -r requirements.txt`，一鍵完成環境安裝)

接著，在 Antigravity 的對話框中，直接對 AI 下達指令即可啟動：

> **`/social`** 或 **「啟動 Social 助手」**

若要進行**系統自我檢測**，請輸入：

> **「驗證」** (啟動全自動測試模式，含自動輸入、選圖與寫入)

## ⌨️ 指令說明 (Command Reference)

本專案使用 Slash Command (斜線指令) 來簡化操作，您的 IDE 會自動讀取 `.agent/workflows/` 中的設定：

| 指令 | 對應檔案 | 功能說明 |
| :--- | :--- | :--- |
| **`/setup`** | `setup.md` | **一鍵安裝**。自動執行 `pip install`，初次使用必跑。 |
| **`/social`** | `social.md` | **啟動 Skill**。喚醒 Universal Social Assistant 開始發文流程。 |
| **`/next`** | `next.md` | **流程推進**。當 AI 生成文案後，輸入此指令可進入下一步 (選圖階段)。 |

## 🔄 互動流程

1. **資訊輸入**：AI 會根據設定的風格範本，詢問貼文分類（Category）、痛點（Pain Point）、大綱與數據。
2. **文案預覽**：AI 會生成符合您 **品牌人設 (Persona)** 的精準文案供你確認。
3. **雲端配圖**：AI 會自動打開你的 Google Drive，請你挑選要搭配的圖片編號。
4. **自動填表**：一切確認後，AI 會自動操作瀏覽器，將所有資料一次填回試算表。

## 📋 目前支援的文案類型與風格 (Templates)

本工具預設提供以下 4 種文案類型，您也可以在 `templates.yaml` 中自行擴充：

### 1. Dev_Progress (開發進度)
*   **戰友陪伴風**: 感性、溫暖，強調「我們一起走過」。使用「我們」、「一起」、「陪伴」等詞彙。
*   **激勵熱血風**: 充滿活力、熱情，強調「戰鬥狀態」。短句有力。使用 ⚡️ 或 🔥。

### 2. Industry_Insights (產業洞察)
*   **犀利觀點風**: 邏輯強、發人深省，專注於「金句」。挑戰共同假設。使用 💡。

### 3. Professional_Report (專業報告)
*   **專業洞察風**: 精準、客觀但真誠，具權威性。以數據開頭，以人性觀察結尾。使用 📊。

### 4. Brand_Image (品牌形象)
*   **溫暖同伴風**: 輕鬆的咖啡廳聊天風格。友善、誠實、帶點幽默。使用 ✨ 或 ☕️。

## 🌍 如何客製化您的品牌？

本工具採 **配置驅動 (Config-Driven)** 設計，您可以輕鬆切換不同品牌。請依照以下「三步驟」進行設定：

#### 1. 建立您的人設 (Persona)
*   **位置**：找到 `skills/universal_social_assistant/resources/` 資料夾。
*   **動作**：複製 `persona_example.md` 這個檔案，並將複本重新命名（例如 `my_brand_persona.md`）。
*   **編輯**：打開新檔案，用白話文描述您的品牌角色（例如：「你是一個幽默的科技顧問...」）。

#### 2. 建立您的風格 (Templates)
*   **位置**：同樣在 `resources/` 資料夾中。
*   **動作**：複製 `templates_example.yaml` 這個檔案，並重新命名（例如 `my_templates.yaml`）。
*   **編輯**：參考裡面的格式，修改或增加您想要的貼文風格（例如：「犀利觀點風」、「溫暖陪伴風」）。

#### 3. 告訴系統使用新設定
*   **位置**：回到專案最外層，打開 `brand_config.json`。
*   **編輯**：將路徑修改為您剛剛建立的檔案名稱。
    ```json
    {
      "brand_name": "您的品牌名稱",
      "persona_path": "skills/universal_social_assistant/resources/my_brand_persona.md",
      "templates_path": "skills/universal_social_assistant/resources/my_templates.yaml",
      ...
    }
    ```

---

### 祝您發文愉快 
如果有任何問題，請聯繫專案負責人。😊
