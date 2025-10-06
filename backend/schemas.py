from pydantic import BaseModel

# ========= 商品関連 =========
class Product(BaseModel):
    """商品マスタ検索用"""
    PRD_ID: int         # 商品一意キー      
    CODE: int           # 商品コード
    NAME: str            # 商品名称
    PRICE: int          # 商品単価

    class Config:
        from_attributes = True      # SQLAlchemyモデルから変換可能にする

# ========= 購入関連 =========
# 購入品
class PurchaseItem(BaseModel):
    """購入商品1件分の情報"""
    PRD_ID: int         # 商品一意キー
    PRD_CODE: str       # 商品コード
    PRD_NAME: str       # 商品名称
    PRD_PRICE: int      # 商品単価

class PurchaseRequest(BaseModel):
    """購入リクエスト"""
    EMP_CD: str | None = None   # 文字列またはNone、デフォルトはNone(= Noneの部分)
    STORE_CD: str = "30"        # 店舗コード、初期値は30
    POS_NO: str = "90"          # POS機ID
    items: list[PurchaseItem]   # 購入品リスト

class PurchaseResponse(BaseModel):
    """購入処理レスポンス"""
    success: bool       # 購入の成否
    total_amount: int   # 合計金額




