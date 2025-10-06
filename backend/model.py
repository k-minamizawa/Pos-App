from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Product(Base):
    __tablename__ = "product"

    PRD_ID = Column(Integer, primary_key=True)
    CODE = Column(Integer, unique=True)     # ユニーク制約があることを設定
    NAME = Column(String(50), nullable=False)
    PRICE = Column(Integer, nullable=False)

    # リレーション：この商品を参照する取引明細
    # Productオブジェクトから、関連するTransactionDetailオブジェクトのリストにアクセスするためのtransaction_detailsという属性（プロパティ）を作成
    # これにより、一対多の関係を構築。例えばmy_product.transaction_detailsのように書くだけで、その商品が含まれるすべての取引明細を簡単に取得可能
    # back_populates="product"　により、TransactionDetailモデル）にも関連付けがあることをSQLAlchemyに伝える
    transaction_details = relationship("TransactionDetail", back_populates="product")

class Transaction(Base):
    __tablename__ = "transaction"
    
    TRD_ID = Column(Integer, primary_key=True)
    DATETIME = Column(TIMESTAMP, nullable=False)
    EMP_CD = Column(String(10), nullable=False)
    STORE_CD = Column(String(5), nullable=False)
    POS_NO = Column(String(3), nullable=False)
    TOTAL_AMT = Column(Integer, nullable=False)
    TTL_AMT_EX_TAX = Column(Integer, nullable=False)

    # リレーション: この取引に紐づく明細
    details = relationship("TransactionDetail", back_populates="transaction")

class TransactionDetail(Base):
    __tablename__ = "transaction_detail"
    
    TRD_ID = Column(Integer, ForeignKey("transaction.TRD_ID"), primary_key=True)
    DTL_ID = Column(Integer, primary_key=True)
    PRD_ID = Column(Integer, ForeignKey("product.PRD_ID"), nullable=False)
    PRD_CODE = Column(String(13), nullable=False)
    PRD_NAME = Column(String(50), nullable=False)
    PRD_PRICE = Column(Integer, nullable=False)
    TAX_CD = Column(String(2), nullable=False)
    
    # リレーション
    transaction = relationship("Transaction", back_populates="details")
    product = relationship("Product", back_populates="transaction_details")