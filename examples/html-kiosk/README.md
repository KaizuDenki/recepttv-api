# HTML キオスク見本 / HTML kiosk sample

Recept TV の LAN API（Kiosk スコープ）だけで動く、来院者用の受付画面の見本です。
1 ファイル、ビルド不要、外部ライブラリなし。自由に作り替えてください。
A single-file sample of a visitor self-ticket screen using only the Recept TV
LAN API Kiosk scope.

## 必要なもの

- Recept TV（キオスク用 API が `Authorization` ヘッダーを CORS で許可している版）
- テレビと同じ LAN にあるタブレットやパソコンのブラウザー

## 使い方

1. `index.html` を置く。**テレビ本体からは配信しないでください**（テレビの
   Console の管理コードと同じ場所になってしまうため）。置き場所の例:
   - LAN 内の Web サーバー（`http://` で配信）
   - 自分の `https://` サイト。この場合、Local Network Access に対応したブラウザー
     （Chrome / Edge 145 以降）で、初回に「ローカル ネットワークへのアクセス」を
     許可する必要があります
2. 開いて、テレビのアドレスとこの端末の名前を入れ「接続を申請する」。
3. テレビの Console の「LAN クライアント」で、画面の 6 桁の番号を確かめ、
   受付させる呼出先を選んで承認する。
4. 受付画面になります。

承認を取り消すと、次の操作で接続画面に戻ります。

## 見本がしていること

- `POST /api/v1/clients/requests`（scope `kiosk`）で申請し、token をブラウザーに保存
- `GET /api/v1/clients/requests/self` で承認を待つ
- `GET /api/v1/kiosk/lanes` で呼出先と入力項目（人数・分類）を読む
- `POST /api/v1/kiosk/reception` で発券。押すたびに新しい `id` を作り、再試行では
  同じ `id` を送るので二重発券しません
- `GET /api/v1/kiosk/status/{id}` で印刷の状態を確かめる

番号を決めるのも、受付票の印刷先を決めるのもテレビです。この画面は頼むだけです。

## 注意

- 画面の固定（ほかの操作をさせない）は、端末の画面固定やキオスク用ブラウザーで行ってください。
- テレビとの通信は LAN 内の暗号化なし HTTP です。token で発券以外はできませんが、
  信頼できる LAN で使ってください。
- 仕様: [`openapi.yaml`](../../openapi.yaml)
