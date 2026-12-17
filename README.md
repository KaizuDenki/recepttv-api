# Recept TV LAN API

[Recept TV](https://recept.tv/) は、受付番号を Android TV に表示して呼び出す、
カイズ電気株式会社の呼び出し表示システムです。このリポジトリは、Recept TV に
自分の受付画面や、電子カルテ・予約システム・AI などをつなぐための
API 仕様と見本を公開しています。

Recept TV shows and calls reception numbers on an Android TV. This repository
publishes the LAN API and samples for building your own kiosk screens and for
connecting reception systems, electronic medical records, or AI tools.

## 中身 / Contents

| | |
| --- | --- |
| [`openapi.yaml`](openapi.yaml) | 第三者が使う範囲の API 仕様（申請と承認、キオスク、外部連携） |
| [`examples/html-kiosk/`](examples/html-kiosk/) | 来院者が自分で受付する画面の見本（HTML 1 ファイル） |
| [`examples/call/`](examples/call/) | 外部システムから番号を呼び出す見本（Python 標準ライブラリ） |

## しくみ / How it works

- API は施設の LAN 内のテレビ 1 台が `http://<テレビのアドレス>:7979/api/v1` で提供します。
- クライアントはまず `POST /clients/requests` で接続を申請し、表示された確認番号を
  施設のスタッフがテレビの Console で照合して承認します。以後は
  `Authorization: Bearer <token>` で呼びます。Console からいつでも取り消せます。
- できることは承認の種類（スコープ）で決まります。
  - **kiosk**: 承認された呼出先の一覧を読む、番号を 1 つ発券する、その結果を読む
  - **display**: 呼び出しを表示する、待ちに追加する、呼出先一覧を読む
- 番号を決めるのも、受付票の印刷先を決めるのもテレビです。

## 大切なこと / Important

- **送るのは受付番号と呼出先だけにしてください。** 患者さんの名前や診療の情報は
  送らないでください。医療情報システムの安全管理は、つなぐ側の責任です。
- 通信は LAN 内の暗号化なし HTTP です。信頼できる LAN で使ってください。
- ブラウザーから呼ぶ見本は、`Authorization` を CORS で許可した版の Recept TV で動きます。
- AI に「この仕様と見本を読んで、うちの○○とつないで」と頼むと作りやすいです。

## サポート / Support

API 仕様についての質問や不具合は Issues へどうぞ。皆さんが作った画面や連携の
中身まではサポートできませんが、作例の紹介は歓迎します。

## License

[MIT](LICENSE) © Kaizu Electric Co., Ltd.
