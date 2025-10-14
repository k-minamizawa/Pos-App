import axios from 'axios';
import { Product, ApiResponse, PurchaseResponse, PurchaseListItem } from '@/types/product';  // 自分で作った型の読み込み


// バックエンドのエンドポイントURLを定数化
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// 商品検索APIの呼び出し
// 引数はcode、戻り値はPromiseで方はApiResponse<Product>
export async function searchProduct(code: string):Promise<ApiResponse<Product>> { 
    try {
        // GETリクエストでバックエンドへ商品コード検索
        // params: { code }：オブジェクトの省略記法（{ code: code }と同じ意味）
        // axiosが自動的に?code=値というクエリパラメータに変換してくれる
        const response = await axios.get(`${API_BASE_URL}/api/products/${code}`);

        // snake?case → camelCaseに変換
        const data = {
            prdId:  response.data.prd_id,
            code:   response.data.code,
            name:   response.data.name,
            price:  response.data.price
        };
    
    return { data };

    }catch (error) {
        return {
            data:null,
            error: '商品がみつかりませんでした'
        };
    }
} 

// 購入API呼び出し
export async function purchase(purchaseList: PurchaseListItem[]): Promise<ApiResponse<PurchaseResponse>> {
  try {
    // 1. リクエストデータの準備（camelCase → snake_case変換）
    const requestData = {
      emp_cd: null,
      store_cd: "30",
      pos_no: "90",
      items: purchaseList.flatMap(item =>
        // 数量分だけ配列を作成して展開
        Array(item.quantity).fill(null).map(() => ({
          prd_id: item.prdId,
          prd_code: item.code,
          prd_name: item.name,
          prd_price: item.price
        }))
    )
    };

    // 2. POSTリクエストでバックエンドへ送信
    const response = await axios.post(
      `${API_BASE_URL}/api/purchase`,
      requestData
    );

    // 3. レスポンスデータの変換（snake_case → camelCase）
    const data: PurchaseResponse = {
      success: response.data.success,
      totalAmount: response.data.total_amount,
      totalAmountExTax: response.data.total_amount_ex_tax
    };

    // 4. 成功レスポンスを返す
    return { data };

  } catch (error) {
    // 5. エラー時の処理
    return {
      data: null,
      error: '購入処理に失敗しました'
    };
  }
}