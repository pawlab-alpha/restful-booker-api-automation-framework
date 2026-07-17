# Restful Booker API 自動化測試框架

這是一個使用 `Python`、`pytest`、`requests` 建立的 API 自動化測試專案，測試目標為公開的 `Restful Booker` API
專案涵蓋 CRUD 主流程、負向測試與 unit mock tests，並透過 client abstraction、fixture 管理與 CI 策略提升可維護性與穩定性。

## 專案重點

- 將 API 呼叫封裝到 `BaseClient`、`AuthClient`、`BookingClient`
- 使用 `conftest.py` 管理 `base_url`、client fixture 與 `auth_token`
- 使用 `BookingDataFactory` 集中管理測試資料
- 建立 CRUD 主流程測試、基本負向測試與 client 層的 mock tests
- 使用 `.env` 管理 `BASE_URL`、`AUTH_USERNAME`、`AUTH_PASSWORD`

## 測試覆蓋

- 整合測試：`ping`、`auth`、`create/get`、`put/get`、`patch/get`、`delete/get`
- 負向測試：錯誤帳密、空帳密、無效 booking id、未授權 `PUT/PATCH/DELETE`
- 單元模擬測試：驗證 `AuthClient` 與 `BookingClient` 是否正確組裝 request

### 專案亮點

- 使用 `BaseClient`、`AuthClient`、`BookingClient` 封裝 API 呼叫，集中管理 URL、headers、payload 與授權資訊
- 將測試分成 `integration`、`negative`、`unit mock` 三層，讓不同測試目的分開管理
- 使用 `BookingDataFactory` 統一管理測試資料，減少重複 payload
- 使用 `conftest.py` 管理 `base_url`、client fixture 與 `auth_token`
- 使用 `.env` 管理 `BASE_URL`、`AUTH_USERNAME`、`AUTH_PASSWORD`
- 建立 GitHub Actions workflow，讓 `unit tests` 自動執行，`integration` 與 `negative tests` 以手動觸發控制外部 API 風險

### 測試分層策略

- `integration tests`：驗證 API 主流程，例如 `create/get`、`put/get`、`patch/get`、`delete/get`
- `negative tests`：驗證錯誤帳密、無效 booking id、未授權操作
- `unit mock tests`：不依賴 public API，專注驗證 client 是否正確組裝 request

## 專案結構

```text
clients/   API client 封裝
data/      測試資料class模板
tests/
  integration/  主流程測試
  negative/     負面測試
  unit/         mock tests
conftest.py     fixture 與環境設定
```

## 執行方式

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
pytest -q
```

## 已知限制

- 本專案使用 public playground API，測試資料可能被重置
- public environment 穩定性不可控
- 因此，部分測試會在操作後立即 `GET` 驗證，降低環境波動影響

## 後續方向

- 補充 CI 使用說明與執行策略
- 增加測試報告輸出
- 擴充更多 mock coverage
