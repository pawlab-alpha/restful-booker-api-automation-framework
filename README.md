# Restful Booker API 自動化測試框架

這是一個使用 `Python`、`pytest`、`requests` 建立的 API 自動化測試專案，測試目標為公開的 `Restful Booker` API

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

## 專案結構

```text
clients/   API client 封裝
data/      測試資料工廠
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
- public environment 穩定性不一定固定
- 部分測試採用操作後立即 `GET` 驗證，降低環境波動影響

## 後續方向

- 加入 schema validation
- 加入 CI workflow
- 擴充更多 mock coverage 與測試報告輸出
