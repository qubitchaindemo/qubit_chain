# 🚀 簡単デプロイガイド（Vercelのみ）

**APIサーバーを別途立てる必要はありません！** VercelだけでフロントエンドとAPIの両方をデプロイできます。

---

## ✅ デプロイ方法（超簡単）

### ステップ1: GitHubにプッシュ

```bash
git add .
git commit -m "Ready for Vercel deployment"
git push
```

### ステップ2: Vercelでデプロイ

1. **https://vercel.com** にアクセス
2. GitHubアカウントでログイン
3. "New Project" → このリポジトリを選択
4. **Root Directory**: `frontend` に設定
5. **環境変数を設定**（Vercelのダッシュボードで）:
   ```
   # バックエンド設定
   BSC_RPC_URL=https://bsc-dataseed.binance.org/
   BSC20_CONTRACT_ADDRESS=0x55d398326f99059fF775485246999027B3197955
   PROJECT_BSC_RECEIVE_ADDRESS=0x1111111111111111111111111111111111111111
   MIN_PAYMENT_AMOUNT=100000000000000000
   DATABASE_URL=sqlite:///./qubit_chain.db
   
   # フロントエンド設定（オプション、開発時のみ）
   VITE_API_URL=/api
   ```
6. **"Deploy"** をクリック

**完了！** これだけです。

---

## 🎯 アーキテクチャ

```
Vercel（単一デプロイ）
├── / → フロントエンド（React + Vite）
└── /api/* → バックエンド（FastAPI Serverless Functions）
```

- ✅ **1つのプラットフォーム** だけで完結
- ✅ **1回のデプロイ** でフロントエンドとAPIの両方が動作
- ✅ **同じドメイン** なのでCORSの問題なし
- ✅ **無料枠** が利用可能

---

## 🔧 設定の詳細

### 自動設定ファイル

プロジェクトには以下の設定ファイルが含まれています：

- **`vercel.json`** - Vercelのルーティング設定
- **`api/index.py`** - Vercel Serverless Functionsのエントリーポイント
- **`api/requirements.txt`** - Python依存関係

これらは自動的に使用されるので、追加設定は不要です。

### ルーティング

- `https://your-app.vercel.app/` → フロントエンド
- `https://your-app.vercel.app/api/*` → FastAPIバックエンド

---

## 🆚 比較：別サーバー vs Vercel統合

| 項目 | 別サーバー（Railway等） | Vercel統合（推奨） |
|------|------------------------|-------------------|
| デプロイ先 | 2箇所 | **1箇所のみ** |
| 設定の複雑さ | 複雑 | **簡単** |
| CORS設定 | 必要 | **不要** |
| 費用 | 2つのサービス | **1つのサービス** |
| メンテナンス | 2箇所管理 | **1箇所のみ** |

---

## ⚠️ 注意事項

### 1. Serverless Functionsの制限

VercelのServerless Functionsには以下の制限があります：

- **実行時間**: 最大60秒（Proプランで300秒）
- **メモリ**: 1GB（Proプランで1GB）
- **タイムアウト**: 10秒（無料）、60秒（Pro）

**このアプリケーションは軽量なので、これらの制限内で問題なく動作します。**

### 2. SQLiteデータベース

Serverless Functionsでは**SQLiteは推奨されません**（一時的なストレージ）。

**解決策**:
- **Vercel Postgres**（推奨）- Vercelの管理PostgreSQL
- **外部PostgreSQL**（Supabase、Neon等の無料サービス）

PostgreSQLを使用する場合は、`backend/db.py` の `DATABASE_URL` をPostgreSQL接続文字列に変更するだけです。

### 3. コールドスタート

初回リクエスト時、Serverless Functionsは少し時間がかかる場合があります（通常1-3秒）。

---

## 🗄️ PostgreSQLへの移行（オプション）

SQLiteからPostgreSQLに移行する場合：

### ステップ1: Vercel Postgresを追加

1. Vercelダッシュボード → "Storage" → "Create Database"
2. "Postgres" を選択
3. 作成完了 → 接続文字列をコピー

### ステップ2: 環境変数を更新

Vercelのダッシュボードで：
```
DATABASE_URL=postgresql://user:pass@host/dbname
```

### ステップ3: requirements.txtに追加

`api/requirements.txt` に以下を追加（既に含まれている場合があります）:
```
psycopg2-binary>=2.9.0
```

これだけでPostgreSQLを使用できます。

---

## 🎉 まとめ

**APIサーバーを別途立てる必要はありません！**

- ✅ Vercelだけですべて動作
- ✅ 設定は最小限
- ✅ 1回のデプロイで完了
- ✅ 無料枠で利用可能

**最も簡単なデプロイ方法です！**


