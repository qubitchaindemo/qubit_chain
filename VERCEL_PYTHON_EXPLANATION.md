# ✅ VercelでPython/FastAPIが動作する理由

## 質問：PythonベースなのにVercelでいけるのか？

**答え：はい、動作します！** VercelはPython 3.7-3.11を正式サポートしています。

---

## 🔧 VercelのPythonサポート

### 対応状況

- ✅ **Python 3.7, 3.8, 3.9, 3.10, 3.11** をサポート
- ✅ **FastAPI, Django, Flask** などが動作
- ✅ **Serverless Functions** として実行

### 仕組み

1. **`api/` ディレクトリ**にPythonファイルを配置
2. **`vercel.json`** で `@vercel/python` を指定
3. **`handler`** 関数をエクスポート
4. Vercelが自動的にPython環境を構築して実行

---

## 🎯 FastAPIを動作させる方法

FastAPIは**ASGI**（Asynchronous Server Gateway Interface）アプリケーションなので、そのままではVercelの形式に合いません。**Mangum**というアダプターを使用します。

### Mangumとは？

Mangumは、ASGIアプリケーション（FastAPI、Starlette等）をAWS LambdaやVercelのServerless Functions形式に変換するアダプターです。

```
FastAPI (ASGI) 
  ↓ [Mangum]
Serverless Function形式
  ↓
Vercelで実行
```

### 現在の設定（既に用意済み）

プロジェクトには既に必要な設定が含まれています：

#### 1. `api/index.py` - Mangumでラップ

```python
from mangum import Mangum
from backend.main import app

handler = Mangum(app, lifespan="off")
```

#### 2. `api/requirements.txt` - Mangumを含む

```
mangum>=0.17.0
fastapi>=0.104.1
# ... その他の依存関係
```

#### 3. `vercel.json` - Pythonランタイム指定

```json
{
  "src": "api/index.py",
  "use": "@vercel/python"
}
```

---

## ⚠️ 注意点と制限

### 1. コールドスタート

初回リクエスト時、Pythonランタイムの起動に**1-3秒**かかることがあります。

### 2. 実行時間制限

- **無料プラン**: 10秒
- **Proプラン**: 60秒

このアプリケーションは軽量なので、通常は問題ありません。

### 3. 依存関係のサイズ

web3.pyなどのライブラリを含めると大きくなる可能性があります。必要に応じて最適化が必要です。

### 4. データベース

SQLiteはServerless Functionsでは永続化されません。本番環境ではPostgreSQLを推奨。

---

## 🆚 より簡単な代替案：Railway

もしVercelの設定が複雑に感じる場合、**Railwayの方がより簡単**です。

### Railwayのメリット

✅ **FastAPIがそのまま動作**（Mangum不要）
✅ **常時起動**（コールドスタートなし）
✅ **実行時間制限なし**
✅ **設定が簡単**（`railway.json` が既に用意済み）

### Railwayのデプロイ

```bash
# 1. railway.app にアクセス
# 2. GitHubリポジトリを選択
# 3. Root Directory: backend に設定
# 4. 環境変数を設定
# 5. デプロイ完了
```

**設定ファイル**: `backend/railway.json` が既に用意されています。

---

## 📊 比較表

| 項目 | Vercel | Railway |
|------|--------|---------|
| **Pythonサポート** | ✅ あり | ✅ あり |
| **FastAPI** | ✅ Mangum必要 | ✅ そのまま動作 |
| **設定の簡単さ** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **コールドスタート** | あり | なし |
| **実行時間制限** | あり | なし |
| **デプロイの簡単さ** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 🎯 推奨

### まず試すなら：**Vercel**

- 既に設定ファイルが用意されている
- フロントエンドとAPIを1箇所で管理
- 無料枠で試せる

### より簡単にしたいなら：**Railway**

- FastAPIがそのまま動作
- 設定が簡単
- コールドスタートなし

---

## 🚀 結論

**はい、VercelでPython/FastAPIは動作します！**

- ✅ VercelはPythonをサポート
- ✅ 設定ファイルが既に用意済み
- ✅ MangumでFastAPIをラップ済み

**もし問題があれば、Railwayがより簡単な代替案です。**


