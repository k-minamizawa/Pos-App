'use client';

import { useState, useRef, useEffect } from 'react';
import { BrowserMultiFormatReader } from '@zxing/library';
import { searchProduct, purchase } from '@/lib/api';
import { Product, PurchaseListItem  } from '@/types/product';

export default function Home() {
  const [product, setProduct] = useState<Product | null>(null);
  const [scanning, setScanning] = useState(false);
  const [error, setError] = useState<string>('');
  const [purchaseList, setPurchaseList] = useState<PurchaseListItem[]>([]);
  const videoRef = useRef<HTMLVideoElement>(null);
  const codeReaderRef = useRef<BrowserMultiFormatReader | null>(null);



  // バーコードスキャン開始
  const startScanning = async () => {
    try {
      setError('');
      setScanning(true);

      const codeReader = new BrowserMultiFormatReader();
      codeReaderRef.current = codeReader;
    
        // カメラデバイスの取得
      const videoInputDevices = await codeReader.listVideoInputDevices();
      if (videoInputDevices.length === 0) {
        setError('カメラが見つかりません');
        setScanning(false);
        return;
      }

      // 背面カメラを探す（environment）
      let selectedDeviceId = videoInputDevices[0].deviceId; // デフォルトは最初のカメラ

      for (const device of videoInputDevices) {
        const label = device.label.toLowerCase();
        // "back", "rear", "environment" などのキーワードで背面カメラを判定
        if (label.includes('back') || 
            label.includes('rear') || 
            label.includes('environment') ||
            label.includes('背面')) {
          selectedDeviceId = device.deviceId;
          break;
        }
      }

      // バーコード読み取り開始（選択したカメラで）
    codeReader.decodeFromVideoDevice(
      selectedDeviceId,  // 背面カメラのIDを使用
      videoRef.current!,
      async (result, error) => {
        if (result) {
          const code = result.getText();
          await handleBarcodeScanned(code);
        }
      }
    );
  } catch (err) {
    setError('カメラの起動に失敗しました');
    setScanning(false);
  }
};

  // バーコード読み取り停止
  const stopScanning = () => {
    if (codeReaderRef.current) {
      codeReaderRef.current.reset();
      codeReaderRef.current = null;
    }
    setScanning(false);
  };

  // バーコード読み取り後の処理
  const handleBarcodeScanned = async (code: string) => {
    stopScanning();
    
    const response = await searchProduct(code);
    
    if (response.error || !response.data) {
      console.log('API_BASE_URL:', process.env.NEXT_PUBLIC_API_URL);
      setError(response.error || '商品が見つかりませんでした');
      setProduct(null);
    } else {
      setProduct(response.data);
      setError('');
    }
  };

  // 購入処理関数
  const handlePurchase = async () => {
    const response = await purchase(purchaseList);

    if (response.error || !response.data) {
      setError(response.error || '購入処理に失敗しました');
    } else {
      alert(`購入完了！\n` +
        `合計金額（税抜）: ¥${response.data.totalAmountExTax.toLocaleString()}\n` +
        `合計金額（税込）: ¥${response.data.totalAmount.toLocaleString()}\n`);
      setPurchaseList([]);  // リストクリア
      setError('');
    }
  };

  


  // 購入リストへ追加
  const handleAddToCart = () => {
    if (!product) return;

    setPurchaseList(prev => {
      // 既存商品を探す
      const existingIndex = prev.findIndex(item => item.prdId === product.prdId)

      if (existingIndex !== -1) {
        // すでにある → 数量を+1
        const newList = [...prev];
        newList[existingIndex].quantity += 1;
        return newList;
      } else {
        // 新規 → 追加
        return [...prev, { 
          prdId: product.prdId,
          code: product.code,
          name: product.name,
          price: product.price,
          quantity: 1 
        }]
      }
    });

    // 表示クリア
    setProduct(null);
  };

  // 合計金額を計算
  const totalAmount = purchaseList.reduce((sum, item) => 
    sum + (item.price * item.quantity), 0
  );

  // クリーンアップ
  useEffect(() => {
    return () => {
      stopScanning();
    };
  }, []);

  return (
    <main className="min-h-screen p-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">POSアプリ</h1>

        {/* スキャンボタン */}
        <div className="mb-6">
          {!scanning ? (
            <button
              onClick={startScanning}
              className="bg-blue-500 hover:bg-blue-600 text-white px-6 py-3 rounded-lg font-semibold"
            >
              バーコードをスキャン
            </button>
          ) : (
            <button
              onClick={stopScanning}
              className="bg-red-500 hover:bg-red-600 text-white px-6 py-3 rounded-lg font-semibold"
            >
              スキャン停止
            </button>
          )}
        </div>

        {/* ビデオプレビュー */}
        {scanning && (
          <div className="mb-6">
            <video
              ref={videoRef}
              className="w-full border-2 border-gray-300 rounded-lg"
            />
          </div>
        )}

        {/* エラーメッセージ */}
        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-6">
            {error}
          </div>
        )}

        {/* 商品情報表示 */}
        {product && (
          <div className="bg-white border border-gray-300 rounded-lg p-6 shadow-md">
            <h2 className="text-xl font-bold mb-4">商品情報</h2>
            <div className="space-y-2">
              <p><span className="font-semibold">商品コード:</span> {product.code}</p>
              <p><span className="font-semibold">商品名:</span> {product.name}</p>
              <p><span className="font-semibold">価格:</span> ¥{product.price.toLocaleString()}</p>
            </div>

            {/* 購入ボタン */}
            <button
              onClick={handleAddToCart}
              className="mt-4 bg-green-500 hover:bg-green-600 text-white px-6 py-2 rounded-lg font-semibold w-full"
            >
              追加
            </button>
          </div>
        )}

        {/* 購入品表示 */}
        {purchaseList.length > 0 && (
          <div className="bg-white border border-gray-300 rounded-lg p-6 shadow-md">
            <h2 className="text-xl font-bold mb-4">購入リスト</h2>
            <div className="space-y-2">
              {purchaseList.map((item, index) => (
                <div key={index} className="flex justify-between border-b pb-2">
                  <div>
                    <p className="font-semibold">{item.name}</p>
                    <p className="text-sm text-gray-600">
                      ¥{item.price.toLocaleString()} × {item.quantity}
                    </p>
                  </div>
                  <p className="font-bold">
                    ¥{(item.price * item.quantity).toLocaleString()}
                  </p>
                </div>
              ))}
            </div>
            <div className="mt-4 pt-4 border-t">
              <p className="text-xl font-bold text-right">
                合計: ¥{totalAmount.toLocaleString()}
              </p>
            </div>
            <button
              onClick={handlePurchase}
              className="mt-4 bg-blue-500 hover:bg-blue-600 text-white px-6 py-3 rounded-lg font-semibold w-full"
            >
              購入
            </button>
          </div>
        )}
      </div>
    </main>
  );
}
