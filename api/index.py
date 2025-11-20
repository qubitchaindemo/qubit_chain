"""
Vercel Serverless Functions用のFastAPIエントリーポイント
Mangumを使用してFastAPIアプリをASGIアプリケーションとしてVercelで動作させます
"""

import sys
import os

# パスを追加してbackendモジュールをインポート可能にする
backend_path = os.path.join(os.path.dirname(__file__), '..', 'backend')
sys.path.insert(0, os.path.abspath(backend_path))

# Mangumをインポート（Vercel Serverless Functions用）
try:
    from mangum import Mangum
except ImportError:
    # Mangumがない場合はインストールが必要
    print("Warning: mangum not installed. Install with: pip install mangum")
    Mangum = None

# バックエンドのmain.pyからappをインポート
from main import app

# Vercel Serverless Functions用のハンドラー
if Mangum:
    handler = Mangum(app, lifespan="off")
else:
    # Mangumがない場合のフォールバック（通常は使用されない）
    def handler(request):
        return app
    
__version__ = "1.0.0"

