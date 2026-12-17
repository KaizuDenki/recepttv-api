# 呼び出し見本 / Call sample

電子カルテ、レセコン、予約システム、自作のツールなどから、Recept TV に
受付番号の呼び出しを出す見本です。Python 標準ライブラリだけで動きます。
Calls a reception number on a Recept TV from another system, using only the
LAN API Display scope.

## 使い方

```bash
python3 recept_call.py --tv 192.168.1.100 pair --name "電子カルテ"
```

表示された 6 桁の番号を、テレビの Console の「LAN クライアント」で照合して承認します（最初の 1 回だけ）。

```bash
python3 recept_call.py lanes
```

```bash
python3 recept_call.py call 12 診察室1 --speak
```

```bash
python3 recept_call.py add 13 診察室1
```

- `lanes` 呼出先の一覧
- `call` 番号を呼出先へ呼び出す（テレビに大きく表示。`--speak` で読み上げ）
- `add` 番号を呼出先の待ちに入れる（表示はしない）

token はこのファイルの隣の `recept_call.json` に保存されます。
登録を取り消すと、次の実行で `pair` からやり直すよう案内します。

## 自分のシステムにつなぐとき

やっていることは HTTP の POST 1 回です。

```bash
curl -X POST http://192.168.1.100:7979/api/v1/notifications \
  -H "Authorization: Bearer <token>" -H "Content-Type: application/json" \
  -d '{"id":"<毎回新しいID>","number":"12","destination":"診察室1"}'
```

- `id` を付けると、通信が切れて同じ呼び出しを送り直しても、テレビは 1 回だけ表示します。
- **送るのは受付番号と呼出先だけにしてください。** 患者さんの名前や診療の情報は
  Recept TV に送らないでください（Recept TV は番号だけを扱う製品です）。
  医療情報システムの安全管理は、つなぐ側のシステムの責任です。
- Display スコープでできるのは、呼び出しの表示、待ちへの追加、呼出先一覧の読み取りだけです。
- 通信は LAN 内の暗号化なし HTTP です。信頼できる LAN で使ってください。

AI に「このスクリプトを参考に、うちの○○から呼び出せるようにして」と頼むと作りやすいです。

仕様: [`openapi.yaml`](../../openapi.yaml)
