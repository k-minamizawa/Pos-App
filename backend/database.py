
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv

# バックエンドのルートディレクトリにある.envファイルを探索
load_dotenv()

# データベース接続に必要な情報を環境変数から取得
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

# データベースURL
# MySQLに、ドライバ（MySQLに接続するためのpythonライブラリpymaysql）を使用
# 文字コードにutf8mb4を指定
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4&ssl_ca=azure-mysql-ca-bundle.pem"

# MySQL接続窓口の働きをするエンジンを作成
engine = create_engine(
    DATABASE_URL,
    echo=True,          # 実行したSQLクエリとそのログがターミナル上に表示（開発者向け）
    pool_size=5,        # 通常時の接続数
    max_overflow=10,    # 追加で作れる接続数
    pool_pre_ping=True  # 接続が切れてないか確認
    )

# エンジンを通してDBとの会話（セッション）をするための設計図を作成
# autocommit=False：データ変更時に、勝手にコミットしないようにする
# autoFlush=False：セッション内の変更を自動的にデータベースに送らない設定
# bind=engine： engine を使ってデータベースと通信するように関連付け（bind）する
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# データベースモデルを定義
# あるクラスをデータベースモデルとして扱えるようにするための親クラスとなる。
Base = declarative_base()

def get_db():
    # DBとのやり取り単位を示すセッションを生成
    db = SessionLocal()
    try:
         yield db       # プールからFastAPIへセッションを渡し、エンドポイント関数の実行を一時停止
    finally:
         db.close()     # FastAPIがセッションをプールに返却