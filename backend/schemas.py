from pydantic import BaseModel, Field

# ========= 商品関連 =========
class Product(BaseModel):
    """商品マスタ検索用"""
    # データベースはエイリアスによる大文字で取り扱い、APIレスポンスは小文字で取り扱い
    prd_id: int = Field(alias="PRD_ID")     # 商品一意キー
    code: str   = Field(alias="CODE")       # 商品コード
    name: str   = Field(alias="NAME")       # 商品名称
    price: int  = Field(alias="PRICE")      # 商品単価

    class Config:
        from_attributes = True      # SQLAlchemyモデルから変換可能にする
        populate_by_name = True     # エイリアスとフィールド名両方を許可
        by_alias = False            # レスポンスはsnake_caseで出力

# ========= 購入関連 =========
# 購入品
class PurchaseItem(BaseModel):
    """購入商品1件分の情報"""
    prd_id: int     = Field(alias="PRD_ID")         # 商品一意キー
    prd_code: str   = Field(alias="PRD_CODE")       # 商品コード
    prd_name: str   = Field(alias="PRD_NAME")       # 商品名称
    prd_price: int  = Field(alias="PRD_PRICE")      # 商品単価

    class Config:
        from_attributes = True      # SQLAlchemyモデルから変換可能にする
        populate_by_name = True     # エイリアスとフィールド名両方を許可
        by_alias = False            # レスポンスはsnake_caseで出力

class PurchaseRequest(BaseModel):
    """購入リクエスト"""
    emp_cd: str | None = None   # 文字列またはNone、デフォルトはNone(= Noneの部分)
    store_cd: str = "30"        # 店舗コード、初期値は30
    pos_no: str = "90"          # POS機ID
    items: list[PurchaseItem]   # 購入品リスト

    class Config:
        populate_by_name = True    # キャメルケースも受け付ける

class PurchaseResponse(BaseModel):
    """購入処理レスポンス"""
    success: bool               # 購入の成否
    total_amount: int           # 合計金額(税込み)
    total_amount_ex_tax: int    # 合計金額(税抜)




