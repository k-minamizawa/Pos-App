/**
 * 商品情報の型定義
 * バックエンドのAPIから返される商品マスタのデータ構造を定義
 * データベースの「商品マスタ」テーブルに対応
 */
 export interface Product {
    prdId: number;      // 商品一意キー
    code: string;       // 商品コード
    name: string;       // 商品名称
    price: number;      // 商品単価
 }

 /**
  * APIレスポンスの汎用型定義
  * API通信の成功・失敗を統一的に扱うための方 
  */
 export interface ApiResponse<T> {
    data: T | null;     // ジェネリック型にするため、使用時に型定義できるようにしている
    error?: string;     // エラー時のみ文字列が入る
 }

/**
 * 購入リストの1アイテム（数量情報付き）
 */
export interface PurchaseListItem {
  prdId: number;
  code: string;
  name: string;
  price: number;
  quantity: number;  // 数量
}

/**
 * 購入APIリクエストのアイテム情報
 */
export interface PurchaseRequestItem {
  prdId: number;
  prdCode: string;
  prdName: string;
  prdPrice: number;
}

/**
 * 購入APIリクエスト
 */
export interface PurchaseRequest {
  empCd?: string;           // レジ担当者コード（任意）
  storeCd: string;          // 店舗コード
  posNo: string;            // POS機ID
  items: PurchaseRequestItem[];
}

/**
 * 購入APIレスポンス
 */
export interface PurchaseResponse {
  success: boolean;
  totalAmount: number;      // 合計金額(税込)
  totalAmountExTax: number; // 合計金額(税抜) 
}