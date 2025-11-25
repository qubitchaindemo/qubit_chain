# 🌐 Qubit Chain 公開方法の推奨

## ⭐ 最推奨：Vercel（単一デプロイ）

**最も簡単でおすすめの方法です。**

### なぜVercelが最適か？

✅ **1つのプラットフォームですべて完結**
- フロントエンド（React）
- バックエンド（FastAPI）
- デプロイ設定済み（`vercel.json` あり）

✅ **設定が超簡単**
- GitHubにプッシュするだけ
- 環境変数を設定するだけ
- 自動デプロイ

✅ **無料枠が充実**
- 個人プロジェクトなら無料で十分
- 帯域幅100GB/月
- Serverless Functions実行時間も無料枠あり

✅ **CORS設定不要**
- フロントエンドとAPIが同じドメイン
- セキュリティ設定が簡単

### デプロイ手順

1. **GitHubにプッシュ**
   ```bash
   git push
   ```

2. **Vercelに接続**
   - https://vercel.com にアクセス
   - GitHubアカウントでログイン
   - "New Project" → リポジトリを選択

3. **設定**
   - Root Directory: **`frontend`** を選択
   - 環境変数を設定（後述）

4. **デプロイ完了**
   - 数分で自動デプロイ
   - URLが発行される

### 必要な環境変数（Vercelダッシュボードで設定）

```
BSC_RPC_URL=https://bsc-dataseed.binance.org/
BSC20_CONTRACT_ADDRESS=0x55d398326f99059fF775485246999027B3197955
PROJECT_BSC_RECEIVE_ADDRESS=あなたのBSCアドレス
MIN_PAYMENT_AMOUNT=100000000000000000
DATABASE_URL=sqlite:///./qubit_chain.db
```

---

## 🥈 第2推奨：Vercel + Vercel Postgres

**本番環境で永続的なデータベースが必要な場合**

### Vercel Postgresを追加する理由

- ✅ SQLiteはServerless Functionsで永続化されない
- ✅ Vercel Postgresは同じプラットフォームで管理
- ✅ 無料枠あり（256MBまで）

### 設定手順

1. **VercelでPostgresデータベースを作成**
   - Vercelダッシュボード → "Storage" → "Create Database"
   - "Postgres" を選択
   - リージョンを選択（Tokyo等）

2. **環境変数を自動設定**
   - Vercel Postgres作成時に `POSTGRES_URL` が自動追加される
   - または手動で `DATABASE_URL` に設定

3. **requirements.txtに追加**
   - `api/requirements.txt` に `psycopg2-binary>=2.9.0` を追加（既に含まれている場合もあります）

4. **完了！**
   - 自動的にPostgreSQLを使用

---

## 🥉 代替案：Vercel（フロントエンド）+ Railway（バックエンド）

**VercelのServerless Functionsが合わない場合**

### いつ使うべきか？

- Serverless Functionsの実行時間制限が気になる場合
- 常時起動が必要な場合
- より柔軟なバックエンド設定が必要な場合

### デプロイ手順

#### 1. バックエンドをRailwayにデプロイ

1. **Railwayにアクセス**
   - https://railway.app
   - GitHubアカウントでログイン

2. **新規プロジェクト作成**
   - "New Project" → "Deploy from GitHub repo"
   - リポジトリを選択
   - **Root Directory**: `backend` に設定

3. **環境変数を設定**
   - Railwayダッシュボードで環境変数を設定（上記と同じ）

4. **デプロイ完了**
   - Railwayが自動的にデプロイ
   - URLをメモ（例: `https://xxx.railway.app`）

#### 2. フロントエンドをVercelにデプロイ

1. **Vercelでデプロイ**
   - Root Directory: `frontend`
   - 環境変数を追加:
     ```
     VITE_API_URL=https://xxx.railway.app
     ```

2. **CORS設定を更新**
   - `backend/main.py` の `FRONTEND_URLS` にVercelのURLを追加

---

## 📊 比較表

| 項目 | Vercel単一 | Vercel + Postgres | Vercel + Railway |
|------|-----------|-------------------|------------------|
| **デプロイ先** | 1箇所 | 1箇所（Postgres含む） | 2箇所 |
| **設定の簡単さ** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **費用** | 無料〜 | 無料〜 | 無料〜 |
| **データベース** | SQLite（一時的） | PostgreSQL（永続） | 選択可能 |
| **実行時間制限** | 60秒（Pro） | 60秒（Pro） | 制限なし |
| **推奨度** | **デモ/個人** | **本番環境** | **高度な要件** |

---

## 🎯 推奨選択の目安

### ✅ Vercel単一を選ぶ場合

- デモやプロトタイプ
- 個人プロジェクト
- データの永続化が不要
- 最も簡単にデプロイしたい

### ✅ Vercel + Vercel Postgresを選ぶ場合

- 本番環境で公開したい
- データを永続化したい
- できるだけ1つのプラットフォームで管理したい
- **最も推奨：本番環境**

### ✅ Vercel + Railwayを選ぶ場合

- Serverless Functionsの制限が気になる
- 長時間実行が必要
- より柔軟な設定が必要
- 複雑でも問題ない

---

## 💰 費用の目安

### Vercel（無料枠）

- **個人アカウント**: 無料
- **Proプラン**: $20/月（より高い実行時間制限、優先サポート）

### Vercel Postgres

- **無料枠**: 256MB、最大15日間バックアップ
- **Hobbyプラン**: $20/月（より多くの容量）

### Railway

- **無料枠**: $5相当のクレジット/月
- **Starterプラン**: $5/月〜

**結論：個人プロジェクトなら無料で始められます！**

---

## 🚀 すぐ始める手順（Vercel単一）

最も簡単な方法です：

```bash
# 1. GitHubにプッシュ
git add .
git commit -m "Ready for deployment"
git push

# 2. Vercelでデプロイ
# - vercel.comにアクセス
# - リポジトリを選択
# - Root Directory: frontend
# - 環境変数を設定
# - Deploy

# 3. 完了！
# 数分でデプロイ完了
```

**詳細は `SIMPLE_DEPLOYMENT.md` を参照してください。**

---

## 🎉 結論

**最も推奨：Vercel + Vercel Postgres**

理由：
- ✅ 1つのプラットフォームで完結
- ✅ 設定が簡単
- ✅ データが永続化される
- ✅ 本番環境に適している
- ✅ 無料枠から始められる

**まずはVercel単一で試して、必要に応じてPostgresを追加するのがおすすめです！**


