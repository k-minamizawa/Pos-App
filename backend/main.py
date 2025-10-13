from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from model import Product as ProductModel
from schemas import Product as ProductSchema


app = FastAPI(title="Pos Backend App", version="1.0.0")

# CORS設定（Cross-Origin Resource Sharing））
# Webページのセキュリティ的なアクセス制限を安全に緩める設定
app.add_middleware(
    CORSMiddleware,     # CORSのルールを処理するための部品（クラス）
    allow_origins=["http://localhost:3000",
                   "https://localhost:3000",
                   "https://172.26.161.162:3000",
                   "https://app-002-gen10-step3-1-node-oshima60.azurewebsites.net"
                   ],     # 許可するオリジン（アクセス元）のリストで格納
    allow_methods=["*"],    # 許可するHTTPメソッドのリスト。"*"はワイルドカードであり、GET, POST, PUT, DELETEなどのすべてのメソッドを許可している
    allow_headers=["*"],    # 許可するヘッダーのリスト。Content-TypeやAuthorizationなど、すべてのヘッダーをリクエストに含めることを許可している。
)

@app.get("/")
def root():
    return {"message": "Pos Backend App is "}

@app.get("/api/products/{code}", response_model=ProductSchema, response_model_by_alias=False)
def search_product(code:str, db: Session = Depends(get_db)):
    """
    商品マスタ検索API

    Args:
        code: 商品コード（文字列）
        db: データベースセッション（依存性注入）
    Returns:
        商品情報 or None（見つからない場合）
    """
    # code列が一致する商品データを取ってくる
    product = db.query(ProductModel).filter(ProductModel.CODE == code).first()

    if product is None:
        raise HTTPException(status_code=404, detail="商品が見つかりません")
    
    return product



