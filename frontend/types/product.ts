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

