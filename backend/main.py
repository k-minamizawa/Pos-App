from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from model import Product as ProductModel
from model import Transaction, TransactionDetail
from schemas import Product as ProductSchema
from schemas import PurchaseRequest as PurchaseRequestSchema
from schemas import PurchaseResponse as PurchaseResponseSchema
from datetime import datetime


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

@app.post("/api/purchase", response_model=PurchaseResponseSchema)
def purchase(request: PurchaseRequestSchema, db: Session = Depends(get_db)):
    try:
        # レジ担当者コードのデフォルト処理
        emp_cd = request.emp_cd if request.emp_cd else "9999999999"

        # Transaction作成
        new_transaction = Transaction(
            DATETIME=datetime.now(),
            EMP_CD=emp_cd,
            STORE_CD=request.store_cd,
            POS_NO=request.pos_no,
            TOTAL_AMT=0,
            TTL_AMT_EX_TAX=0
        )
        # 新しい取引をデータベースに追加
        db.add(new_transaction)
        db.flush()

        # TransactionDetail作成
        for idx, item in enumerate(request.items, start=1):
            detail = TransactionDetail(
                TRD_ID=new_transaction.TRD_ID,
                DTL_ID=idx,
                PRD_ID=item.prd_id,
                PRD_CODE=item.prd_code,
                PRD_NAME=item.prd_name,
                PRD_PRICE=item.prd_price,
                TAX_CD="10"
            )
            db.add(detail)

        # 合計金額計算
        total_ex_tax = sum(item.prd_price for item in request.items)
        total_amount = int(total_ex_tax * 1.1)

        # Transactionの合計金額を更新
        new_transaction.TTL_AMT_EX_TAX = total_ex_tax
        new_transaction.TOTAL_AMT = total_amount

        # コミット
        db.commit()

        return PurchaseResponseSchema(
            success=True,
            total_amount=total_amount,
            total_amount_ex_tax=total_ex_tax
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"購入処理に失敗: {str(e)}")


