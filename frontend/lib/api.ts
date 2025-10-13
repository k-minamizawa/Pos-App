import axios from 'axios';
import { Product, ApiResponse } from '@/types/product';  // 自分で作った型の読み込み


// バックエンドのエンドポイントURLを定数化
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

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
