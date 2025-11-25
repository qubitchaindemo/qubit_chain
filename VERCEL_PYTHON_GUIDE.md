# ✅ VercelでPython/FastAPIを動作させる方法

## 質問：PythonベースなのにVercelでいけるのか？

**答え：はい、いけます！** VercelはPython 3.7-3.11をサポートしています。

---

## 🔧 VercelのPythonサポート

Vercelは以下のPythonランタイムをサポート：
- Python 3.7
- Python 3.8
- Python 3.9
- Python 3.10
- **Python 3.11** ← このプロジェクトで使用

### 動作の仕組み

1. **`vercel.json`** で `@vercel/python` を使用
2. **`api/` ディレクトリ**にPythonファイルを配置
3. **`handler`** 関数をエクスポート
4. Vercelが自動的にPython環境を構築

---

## 🎯 FastAPIをVercelで動作させる方法

FastAPIは**ASGI**（Asynchronous Server Gateway Interface）アプリケーションなので、そのままでは動作しません。**Mangum**というアダプターを使用します。

### Mangumとは？

Mangumは、ASGIアプリケーション（FastAPI、Starlette等）をAWS LambdaやVercelのServerless Functionsで動作させるためのアダプターです。

### 現在の設定

プロジェクトには既に以下の設定が含まれています：

1. **`api/index.py`** - MangumでFastAPIをラップ
2. **`api/requirements.txt`** - Mangumを含む依存関係
3. **`vercel.json`** - Pythonランタイムの設定

```python
# api/index.py の要点
from mangum import Mangum
from backend.main import app

handler = Mangum(app, lifespan="off")
```

これで、FastAPIアプリがVercelのServerless Functionsとして動作します。

---

## 🚀 デプロイ手順

### ステップ1: requirements.txtを確認

`api/requirements.txt` に以下が含まれていることを確認：

```
mangum>=0.17.0
fastapi>=0.104.1
# ... その他の依存関係
```

### ステップ2: Vercelにデプロイ

1. GitHubにプッシュ
2. Vercelでプロジェクトを作成
3. Root Directory: `frontend` を設定
4. 環境変数を設定
5. デプロイ

### ステップ3: 動作確認

- `https://your-app.vercel.app/` → フロントエンド
- `https://your-app.vercel.app/api/` → FastAPIのルートエンドポイント

---

## ⚠️ 注意事項と制限

### 1. コールドスタート

初回リクエスト時、Pythonランタイムの起動に1-3秒かかる場合があります。

### 2. 実行時間制限

- **無料プラン**: 10秒
- **Proプラン**: 60秒（Hobby: 10秒）
- **Enterprise**: 300秒

このアプリケーションは軽量なので、通常は問題ありません。

### 3. 依存関係のサイズ

- Serverless Functionsのサイズ制限: 50MB（解凍後250MB）
- web3.pyやその他のライブラリを含めると大きくなる可能性あり
- 必要に応じて、不要な依存関係を削除

### 4. データベース

SQLiteはServerless Functionsでは永続化されません。本番環境ではPostgreSQLを推奨：
- Vercel Postgres（推奨）
- Supabase（無料）
- Neon（無料）

---

## 🔍 トラブルシューティング

### 問題1: Mangumがインポートできない

**解決策**: `api/requirements.txt` に `mangum>=0.17.0` が含まれているか確認

### 問題2: モジュールが見つからない

**解決策**: `api/index.py` でパスが正しく設定されているか確認

```python
sys.path.insert(0, os.path.abspath(backend_path))
```

### 問題3: タイムアウト

**解決策**: 
- Proプランにアップグレード（60秒制限）
- または、重い処理をバックグラウンドジョブに移行

---

## 🆚 代替案：より簡単な方法

もしVercelのServerless Functionsで問題が発生する場合、以下の代替案があります：

### 1. Railway（最も簡単）

- Pythonの常時起動サーバー
- 設定が簡単
- 無料枠あり

```bash
# 設定済み: backend/railway.json
```

### 2. Render

- Python Web Service
- 無料枠あり（15分非アクティブでスリープ）

```bash
# 設定済み: backend/render.yaml
```

### 3. Fly.io

- グローバルデプロイ
- 無料枠あり

---

## 📊 比較：Vercel vs Railway

| 項目 | Vercel Serverless | Railway |
|------|------------------|---------|
| **Pythonサポート** | ✅ あり | ✅ あり |
| **FastAPI** | ✅ Mangum必要 | ✅ そのまま動作 |
| **設定の簡単さ** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **コールドスタート** | あり（1-3秒） | なし |
| **実行時間制限** | あり（10-60秒） | なし |
| **費用** | 無料〜 | 無料〜 |

---

## 🎯 推奨

### Vercelを使う場合

✅ **メリット**:
- フロントエンドとAPIを1箇所で管理
- 同じドメインでCORS設定不要
- 自動スケーリング

⚠️ **注意**:
- Mangumの設定が必要（既に設定済み）
- コールドスタートの可能性
- 実行時間制限

### Railwayを使う場合（より簡単）

✅ **メリット**:
- FastAPIがそのまま動作（設定不要）
- 常時起動でコールドスタートなし
- 実行時間制限なし

⚠️ **注意**:
- 別途フロントエンドをデプロイする必要がある
- CORS設定が必要

---

## 🚀 結論

**はい、VercelでPython/FastAPIは動作します！**

ただし：
1. Mangumアダプターが必要（**既に設定済み**）
2. 設定ファイル（`vercel.json`, `api/index.py`）が**既に用意済み**
3. 実際にデプロイして動作確認が必要

**もし問題があれば、Railwayがより簡単な代替案です。**

