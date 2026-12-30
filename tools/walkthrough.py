#!/usr/bin/env python3
"""Start, play and save a ToTEngine walkthrough record in this repository.

    python3 tools/walkthrough.py start NAME --scenario S --side N --seed N [--engine DIR] [--home DIR] [--policy P] [--side-name TEXT] [--note TEXT]
    python3 tools/walkthrough.py ask NAME [COMMAND ...]
    python3 tools/walkthrough.py finish NAME
    python3 tools/walkthrough.py import NAME --scenario S --side N --seed N --orders FILE [--result TEXT] [--note TEXT]
    python3 tools/walkthrough.py list | show NAME | sync

A record lives in records/NAME/: record.json, orders.json and session.log.
Canonical judged records stay in the ToTEngine software repository under docs/play.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECORDS = ROOT / "records"
INDEX = ROOT / "walkthroughs.json"
PAGE = ROOT / "WALKTHROUGHS.md"
DIFFICULTIES = ["Chieftain", "Warlord", "Prince", "King", "Emperor", "Deity"]
BARBARIANS = ["Villages Only", "Roving Bands", "Restless Tribes", "Raging Hordes"]


def level_text(rec):
    def one(value, names):
        if value is None:
            return "-"
        return f"{value} {names[value]}" if isinstance(value, int) and 0 <= value < len(names) else str(value)
    return f"diff {one(rec.get('difficulty'), DIFFICULTIES)} / barb {one(rec.get('barbarian_level'), BARBARIANS)}"


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


def engine_dir(arg=None):
    value = arg or os.environ.get("TOTENGINE_DIR")
    if not value:
        value = ROOT.parent / "totengine"
    p = Path(value).expanduser().resolve()
    if not (p / "tools" / "player" / "hand.py").is_file():
        raise SystemExit(f"not a ToTEngine checkout: {p} (use --engine or TOTENGINE_DIR)")
    return p


def git_info(engine):
    def run(*words):
        r = subprocess.run(["git", "-C", str(engine), *words], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else ""
    commit = run("rev-parse", "--short=8", "HEAD")
    dirty = bool(run("status", "--porcelain"))
    return commit, dirty


def valid_name(name):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", name):
        raise SystemExit("record name must be letters, digits, dot, dash or underscore")
    return name


def record_dir(name):
    return RECORDS / valid_name(name)


def read_record(name):
    p = record_dir(name) / "record.json"
    if not p.is_file():
        raise SystemExit(f"no such walkthrough record: {name}")
    return json.loads(p.read_text())


def write_record(name, rec):
    rec["updated"] = now()
    (record_dir(name) / "record.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")


def socket_path(name, rec):
    p = rec.get("socket")
    if not p:
        return None
    return Path(p) if p.startswith("/") else ROOT / p


def send(sock_path, text, timeout=120):
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        s.connect(str(sock_path))
        s.sendall(text.encode())
        s.shutdown(socket.SHUT_WR)
        chunks = []
        while True:
            b = s.recv(65536)
            if not b:
                break
            chunks.append(b)
    return b"".join(chunks).decode()


def load_prompt(engine, scenario, side, seed, policy, difficulty=None):
    player_dir = str(Path(engine) / "tools" / "player")
    if player_dir not in sys.path:
        sys.path.insert(0, player_dir)
    import hand
    return hand.Prompt(scenario, int(side), int(seed), policy=policy, difficulty=difficulty)


def sync():
    data = json.loads(INDEX.read_text())
    rows = data.get("canonical", [])
    lines = ["# Walkthrough records", "",
             "Private working list. Canonical judged records remain in the public software repository under [docs/play](https://github.com/diegoami/totengine/tree/main/docs/play); new records live here under `records/`.", "",
             "## Canonical judged records (in ToTEngine)", "",
             "| Record | Scenario | Side | Difficulty / barbarians | Status | Result | Records |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    def cell(x):
        return str(x or "-").replace("|", "/").replace("\n", " ")
    for r in rows:
        link = f"[{r['id']}]({r['url']})" if r.get("url") else r["id"]
        lines.append("| " + " | ".join(cell(x) for x in [link, r.get("scenario"), r.get("side"), level_text(r), r.get("status"), r.get("result"), r.get("canonical")]) + " |")
    lines += ["", "## Working records (in this repository)", "",
              "| Record | Scenario | Side | Seed | Difficulty / barbarians | Status | Result |", "| --- | --- | --- | ---: | --- | --- | --- |"]
    local = sorted(RECORDS.glob("*/record.json"))
    if not local:
        lines.append("| - | - | - | - | - | - | - |")
    for p in local:
        r = json.loads(p.read_text())
        res = r.get("result_text") or (json.dumps(r["result"], ensure_ascii=False)[:160] if r.get("result") else "")
        lines.append("| " + " | ".join(cell(x) for x in [f"[{r['id']}](records/{r['id']}/record.json)", r.get("scenario"), r.get("side_name") or r.get("side"), r.get("seed"), level_text(r), r.get("status"), res]) + " |")
    lines.append("")
    PAGE.write_text("\n".join(lines))
    return len(local)


def cmd_start(args):
    name = valid_name(args.name)
    d = record_dir(name)
    if (d / "record.json").exists():
        raise SystemExit(f"record already exists: {name}")
    if not os.environ.get("CIVTOT_HOME") and not args.home:
        raise SystemExit("set CIVTOT_HOME or pass --home to start")
    engine = engine_dir(args.engine)
    commit, dirty = git_info(engine)
    d.mkdir(parents=True, exist_ok=True)
    sock = f"records/{name}/session.sock"
    if len(str(ROOT / sock)) >= 100:
        sock = "/tmp/totwalk-" + hashlib.sha1(name.encode()).hexdigest()[:16] + ".sock"
    rec = {
        "id": name, "scenario": args.scenario, "side": int(args.side),
        "side_name": args.side_name, "seed": int(args.seed), "policy": args.policy,
        "player": "human", "engine_commit": commit, "engine_dirty": dirty,
        "created": now(), "updated": now(), "status": "in_progress",
        "orders": None, "result_text": None, "notes": args.note or "",
        "difficulty": args.difficulty, "barbarian_level": None,
        "socket": sock, "pid": None,
    }
    write_record(name, rec)
    env = dict(os.environ)
    if args.home:
        env["CIVTOT_HOME"] = str(Path(args.home).expanduser().resolve())
    log = open(d / "session.log", "wb")
    words = [sys.executable, str(Path(__file__).resolve()), "serve", name, "--engine", str(engine)]
    proc = subprocess.Popen(words, cwd=ROOT, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    sp = socket_path(name, rec)
    for _ in range(100):
        if sp.exists():
            break
        if proc.poll() is not None:
            log.flush()
            raise SystemExit(f"prompt server stopped; see {d / 'session.log'}")
        time.sleep(0.1)
    else:
        raise SystemExit("prompt server did not create its socket")
    rec["pid"] = proc.pid
    write_record(name, rec)
    sync()
    print(f"started record {name} (engine {commit}{' dirty' if dirty else ''})")
    print(f"  attach: python3 tools/walkthrough.py ask {name}")
    print(f"  finish: python3 tools/walkthrough.py finish {name}")
    print(f"  files:  {d}")


def cmd_serve(args):
    name = valid_name(args.name)
    rec = read_record(name)
    engine = engine_dir(args.engine)
    sp = socket_path(name, rec)
    if sp.exists():
        sp.unlink()
    sp.parent.mkdir(parents=True, exist_ok=True)
    seat = load_prompt(engine, rec["scenario"], rec["side"], rec["seed"], rec.get("policy", "original-units-1"), rec.get("difficulty"))
    rec["difficulty"] = seat.hello.get("difficulty")
    rec["barbarian_level"] = seat.hello.get("barbarian_level")
    write_record(name, rec)
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind(str(sp))
    server.listen()
    stopping = False
    def stop(*_a):
        nonlocal stopping
        stopping = True
        try:
            server.close()
        except OSError:
            pass
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    try:
        while not stopping:
            try:
                peer, _ = server.accept()
            except OSError:
                break
            with peer, peer.makefile("r") as f:
                text = f.read()
                if text.strip() == "quit":
                    peer.sendall(b"")
                    stopping = True
                    break
                out = seat.run(text)
                peer.sendall(out.encode())
    finally:
        try:
            server.close()
        except OSError:
            pass
        if sp.exists():
            try:
                sp.unlink()
            except OSError:
                pass
        orders = seat.recorded()
        (record_dir(name) / "orders.json").write_text(json.dumps(orders, indent=1, ensure_ascii=False) + "\n")
        rec["orders"] = "orders.json"
        rec["result"] = seat.over
        if seat.over:
            rec["status"] = "finished"
            rec["result_text"] = json.dumps(seat.over, ensure_ascii=False)
        else:
            rec["status"] = "unfinished"
        rec["turn"] = seat.state.get("turn") if seat.state else None
        rec["pid"] = None
        write_record(name, rec)
        sync()


def cmd_ask(args):
    rec = read_record(args.name)
    sp = socket_path(args.name, rec)
    if not sp or not sp.exists():
        raise SystemExit(f"no running prompt for {args.name}; start it with: python3 tools/walkthrough.py start ...")
    if args.commands:
        text = "\n".join(args.commands) + "\n"
        sys.stdout.write(send(sp, text))
        return
    if sys.stdin.isatty():
        while True:
            try:
                line = input("walk> ")
            except EOFError:
                break
            if not line.strip():
                continue
            sys.stdout.write(send(sp, line + "\n"))
            sys.stdout.flush()
            if line.strip() == "quit":
                break
    else:
        sys.stdout.write(send(sp, sys.stdin.read()))


def cmd_finish(args):
    rec = read_record(args.name)
    sp = socket_path(args.name, rec)
    if sp and sp.exists():
        try:
            send(sp, "quit\n")
        except OSError:
            pass
    for _ in range(100):
        rec = read_record(args.name)
        if not rec.get("pid"):
            break
        time.sleep(0.1)
    rec = read_record(args.name)
    sync()
    print(json.dumps({k: rec.get(k) for k in ("id", "status", "turn", "orders", "result_text")}, indent=1, ensure_ascii=False))


def cmd_import(args):
    name = valid_name(args.name)
    d = record_dir(name)
    if (d / "record.json").exists():
        raise SystemExit(f"record already exists: {name}")
    src = Path(args.orders)
    if not src.is_file():
        raise SystemExit(f"orders file not found: {src}")
    data = json.loads(src.read_text())
    for k in ("scenario", "civ", "seed", "orders"):
        if k not in data:
            raise SystemExit(f"{src} is not an orders record (missing {k})")
    if int(data["civ"]) != int(args.side) or int(data["seed"]) != int(args.seed):
        raise SystemExit("side/seed do not match the orders file")
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, d / "orders.json")
    rec = {
        "id": name, "scenario": args.scenario, "side": int(args.side),
        "side_name": args.side_name, "seed": int(args.seed),
        "policy": data.get("policy", "original-units-1"), "player": args.player,
        "engine_commit": data.get("commit"), "engine_dirty": None,
        "created": now(), "updated": now(),
        "status": "finished" if data.get("board") else "unfinished",
        "orders": "orders.json", "result_text": args.result,
        "difficulty": data.get("difficulty"), "barbarian_level": data.get("barbarian_level"),
        "result": None, "notes": args.note or "",
        "source_orders": str(src), "socket": None, "pid": None,
    }
    write_record(name, rec)
    sync()
    print(f"imported {name} into {d}")


def cmd_list(_args):
    data = json.loads(INDEX.read_text())
    print("CANONICAL (in ToTEngine docs/play)")
    for r in data.get("canonical", []):
        print(f"  {r['id']}: {r.get('scenario')} — {r.get('side')} — {level_text(r)} — {r.get('status')} — {r.get('url')}")
    print("WORKING (records/)")
    local = sorted(RECORDS.glob("*/record.json"))
    if not local:
        print("  (none)")
    for p in local:
        r = json.loads(p.read_text())
        res = r.get("result_text") or ""
        print(f"  {r['id']}: {r.get('scenario')} — side {r.get('side_name') or r.get('side')} — seed {r.get('seed')} — {level_text(r)} — {r.get('status')} {res[:80]}")


def cmd_show(args):
    rec = read_record(args.name)
    print(json.dumps(rec, indent=1, ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("start")
    s.add_argument("--difficulty", type=int, choices=range(6))
    s.add_argument("name")
    s.add_argument("--scenario", required=True)
    s.add_argument("--side", required=True, type=int)
    s.add_argument("--seed", required=True, type=int)
    s.add_argument("--engine")
    s.add_argument("--home")
    s.add_argument("--policy", default="original-units-1")
    s.add_argument("--side-name")
    s.add_argument("--note", default="")
    s.set_defaults(func=cmd_start)

    s = sub.add_parser("serve")
    s.add_argument("name")
    s.add_argument("--engine")
    s.set_defaults(func=cmd_serve)

    s = sub.add_parser("ask")
    s.add_argument("name")
    s.add_argument("commands", nargs="*")
    s.set_defaults(func=cmd_ask)

    s = sub.add_parser("finish")
    s.add_argument("name")
    s.set_defaults(func=cmd_finish)

    s = sub.add_parser("import")
    s.add_argument("name")
    s.add_argument("--scenario", required=True)
    s.add_argument("--side", required=True, type=int)
    s.add_argument("--seed", required=True, type=int)
    s.add_argument("--orders", required=True)
    s.add_argument("--side-name")
    s.add_argument("--result", default="")
    s.add_argument("--note", default="")
    s.add_argument("--player", default="imported")
    s.set_defaults(func=cmd_import)

    s = sub.add_parser("list")
    s.set_defaults(func=cmd_list)

    s = sub.add_parser("show")
    s.add_argument("name")
    s.set_defaults(func=cmd_show)

    s = sub.add_parser("sync")
    s.set_defaults(func=lambda a: sync())

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
