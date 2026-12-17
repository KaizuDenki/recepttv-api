#!/usr/bin/env python3
"""Call a reception number on a Recept TV from another system (sample).

Uses only the Python standard library and the TV's LAN API Display scope
(client grant): it can show a call, add a waiting item and read the lane list,
nothing else. Send reception numbers only, never patient names or clinical data.

  python3 recept_call.py --tv 192.168.1.100 pair --name "電子カルテ"
  python3 recept_call.py lanes
  python3 recept_call.py call 12 診察室1 [--speak]
  python3 recept_call.py add 13 診察室1

The token is kept in recept_call.json next to this file.
"""
import argparse, json, pathlib, sys, time, urllib.error, urllib.request, uuid

PORT = 7979
STATE = pathlib.Path(__file__).with_name("recept_call.json")


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def api(state, method, path, body=None):
    req = urllib.request.Request(
        f"http://{state['tv']}:{PORT}/api/v1{path}", method=method,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Content-Type": "application/json"} if body is not None else {})
    if state.get("token"):
        req.add_header("Authorization", f"Bearer {state['token']}")
    try:
        with urllib.request.urlopen(req, timeout=9) as res:
            raw = res.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read())
        except ValueError:
            err = {}
        code = err.get("code", "")
        if code == "grant_pending":
            sys.exit("テレビの Console でこのクライアントを承認してください。")
        if code == "grant_revoked":
            STATE.unlink(missing_ok=True)
            sys.exit("登録が取り消されています。pair からやり直してください。")
        sys.exit(f"テレビが断りました: HTTP {e.code} {code} {err.get('message', '')}".rstrip())
    except OSError as e:
        sys.exit(f"テレビにつながりません: {e}")


def pair(state, name):
    r = api(state, "POST", "/clients/requests", {"name": name, "scope": "display"})
    state["token"] = r["token"]
    STATE.write_text(json.dumps(state))
    print(f"確認番号 {r['code']} — テレビの Console の「LAN クライアント」で照合して承認してください。")
    while api(state, "GET", "/clients/requests/self").get("state") != "granted":
        time.sleep(3)
    print("承認されました。")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tv", help="テレビの LAN IPv4 アドレス（初回のみ）")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("pair"); s.add_argument("--name", default="外部連携")
    sub.add_parser("lanes")
    s = sub.add_parser("call"); s.add_argument("number"); s.add_argument("destination")
    s.add_argument("--speak", action="store_true", help="テレビで読み上げる")
    s = sub.add_parser("add"); s.add_argument("number"); s.add_argument("destination")
    a = p.parse_args()

    state = load()
    if a.tv:
        state = {"tv": a.tv}
    if "tv" not in state:
        sys.exit("最初に --tv でテレビのアドレスを指定してください。")
    if a.cmd == "pair":
        return pair(state, a.name)
    if not state.get("token"):
        sys.exit("先に pair で登録してください。")
    if a.cmd == "lanes":
        print("\n".join(api(state, "GET", "/settings/lanes")["destinations"]))
    elif a.cmd == "call":
        # The id makes a retry of the same call harmless: the TV shows it once.
        api(state, "POST", "/notifications", {"id": str(uuid.uuid4()), "number": a.number,
                                              "destination": a.destination, "speak": a.speak})
        print(f"{a.number} 番を {a.destination} へ呼び出しました。")
    elif a.cmd == "add":
        api(state, "POST", "/call-tray/items", {"id": str(uuid.uuid4()), "number": a.number,
                                                "destination": a.destination})
        print(f"{a.number} 番を {a.destination} の待ちに入れました。")


if __name__ == "__main__":
    main()
