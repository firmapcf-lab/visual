import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NETWORK = json.loads((ROOT / "network.json").read_text(encoding="utf-8"))
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

def main():
    report = {
        "run_at": utc_now(),
        "network": NETWORK["name"],
        "mode": NETWORK["mode"],
        "approval_required": NETWORK["approval_required"],
        "status": "ready_for_human_review",
        "agents": []
    }

    for agent in NETWORK["agents"]:
        report["agents"].append({
            "id": agent["id"],
            "role": agent["role"],
            "status": "queued",
            "responsibility": agent["responsibility"],
            "outputs": agent["outputs"],
            "approval": agent["approval"]
        })

    (OUT / "network_status.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
