# Qubit Chain デプロイメントガイド

## デプロイ戦略の選択肢

Qubit Chainは**フロントエンド（React + Vite）**と**バックエンド（FastAPI）**の2つのサーバーで構成されています。

### 🎯 推奨デプロイ方法

#### オプション1: **Vercel（フロントエンド） + Railway（バックエンド）** ⭐ 最も簡単

- ✅ **Vercel**: フロントエンドの静的ホスティング（無料枠あり）
- ✅ **Railway**: バックエンドの常時起動サーバー（無料枠あり）
- ✅ 設定が簡単で、それぞれ最適なプラットフォームを使用

#### オプション2: **Vercel（フロントエンド） + Render（バックエンド）**

- ✅ **Vercel**: フロントエンド
- ✅ **Render**: バックエンド（無料枠あり、15分非アクティブでスリープ）

#### オプション3: **単一プラットフォーム（Railway/Render/Fly.io）**

- ✅ 両方のサーバーを同じプラットフォームで管理
- ✅ 設定がシンプル
- ⚠️ フロントエンドが静的サイトとして最適化されない可能性

---

## 🚀 オプション1: Vercel + Railway デプロイ手順

### ステップ1: バックエンドをRailwayにデプロイ

1. **Railwayアカウント作成**
   - https://railway.app にアクセス
   - GitHubアカウントでログイン

2. **新しいプロジェクト作成**
   - "New Project" → "Deploy from GitHub repo"
   - このリポジトリを選択
   - Root Directoryを `backend` に設定

3. **環境変数設定**
   Railwayのダッシュボードで以下の環境変数を設定：

   ```
   BSC_RPC_URL=https://bsc-dataseed.binance.org/
   BSC20_CONTRACT_ADDRESS=0x55d398326f99059fF775485246999027B3197955
   PROJECT_BSC_RECEIVE_ADDRESS=あなたのBSCアドレス
   MIN_PAYMENT_AMOUNT=100000000000000000
   DATABASE_URL=sqlite:///./qubit_chain.db
   ```

4. **デプロイ設定**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5. **デプロイ完了**
   - Railwayが自動的にデプロイ
   - バックエンドのURLをメモ（例: `https://qubit-chain-api.railway.app`）

### ステップ2: フロントエンドをVercelにデプロイ

1. **環境変数の準備**
   - バックエンドAPIのURLを取得（Railwayから）

2. **フロントエンドのAPI設定を更新**

   `frontend/src/api.ts` を更新：
   ```typescript
   // 本番環境では環境変数から取得
   const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
   ```

3. **Vercelにデプロイ**
   - https://vercel.com にアクセス
   - GitHubアカウントでログイン
   - "New Project" → このリポジトリを選択
   - **Root Directory**: `frontend` を選択
   - **Framework Preset**: Vite を選択
   - **Environment Variables**:
     ```
     VITE_API_URL=https://qubit-chain-api.railway.app
     ```
   - "Deploy" をクリック

4. **ビルド設定**
   - Build Command: `npm run build`（自動検出される）
   - Output Directory: `dist`（自動検出される）

---

## 🔧 オプション2: Render デプロイ手順

### バックエンドをRenderにデプロイ

1. **Renderアカウント作成**
   - https://render.com にアクセス
   - GitHubアカウントでログイン

2. **新しいWeb Service作成**
   - "New" → "Web Service"
   - このリポジトリを選択
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

3. **環境変数設定**
   Renderのダッシュボードで環境変数を設定（Railwayと同じ）

4. **Static Site（フロントエンド）作成**
   - "New" → "Static Site"
   - 同じリポジトリを選択
   - **Root Directory**: `frontend`
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`

---

## 🌐 オプション3: 単一プラットフォーム（Railway）

### Railwayで両方をデプロイ

1. **バックエンドサービス**
   - 上記のRailway手順に従う

2. **フロントエンドサービス（別サービス）**
   - Railwayで新しいサービスを作成
   - Root Directory: `frontend`
   - Build Command: `npm install && npm run build`
   - Start Command: `npx serve -s dist -l $PORT`
   - 環境変数: `VITE_API_URL=<バックエンドURL>`

---

## 📝 必要な設定変更

### 1. CORS設定の更新

`backend/main.py` のCORS設定を本番環境のURLに更新：

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://your-frontend-domain.vercel.app",  # VercelのURLを追加
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 2. フロントエンドのAPI URL設定

`frontend/src/api.ts` を環境変数に対応：

```typescript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
```

### 3. 環境変数の設定

フロントエンド（Vercel）:
- `VITE_API_URL`: バックエンドAPIのURL

バックエンド（Railway/Render）:
- `BSC_RPC_URL`
- `BSC20_CONTRACT_ADDRESS`
- `PROJECT_BSC_RECEIVE_ADDRESS`
- `MIN_PAYMENT_AMOUNT`
- `DATABASE_URL`

---

## 🗄️ データベースの考慮事項

**SQLiteは本番環境には適していません。** 以下のオプションを検討：

### PostgreSQL（推奨）

1. **Railway Postgres**
   - RailwayでPostgreSQLデータベースを作成
   - `DATABASE_URL` に接続文字列を設定

2. **Render Postgres**
   - RenderでPostgreSQLデータベースを作成
   - `DATABASE_URL` に接続文字列を設定

3. **SQLAlchemyの設定変更**
   `backend/db.py` でPostgreSQLを使用する場合、SQLAlchemyは自動的に認識します。

---

## 🎯 最も簡単なデプロイ方法

**推奨**: Vercel（フロントエンド） + Railway（バックエンド）

理由：
- ✅ 設定が最も簡単
- ✅ 無料枠が充実
- ✅ 自動デプロイ（GitHub連携）
- ✅ スケーリングが簡単

---

## 📚 参考リンク

- [Vercel ドキュメント](https://vercel.com/docs)
- [Railway ドキュメント](https://docs.railway.app)
- [Render ドキュメント](https://render.com/docs)

---

## ⚠️ 注意事項

1. **CORS設定**: 本番環境のフロントエンドURLを必ず追加
2. **環境変数**: 機密情報（APIキー等）は環境変数で管理
3. **データベース**: 本番環境ではPostgreSQLを推奨
4. **HTTPS**: 両方のサービスでHTTPSを使用（自動で有効）


