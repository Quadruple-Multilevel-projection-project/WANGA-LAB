#!/usr/bin/env python3
"""Validate the 14-block configuration without executing its semantic rules."""
from __future__ import annotations
import argparse, json
from pathlib import Path

def validate(root: Path):
    config=json.loads((root/"johnson_neural_system/config/weight_blocks_14.json").read_text(encoding="utf-8"))
    blocks=config.get("blocks",[])
    if len(blocks)!=14: raise ValueError("Expected exactly 14 weight blocks")
    ids=[b["block_id"] for b in blocks]
    expected=[f"W-BLK-{i:02d}" for i in range(1,15)]
    if ids!=expected: raise ValueError("Block IDs/order must be W-BLK-01..14")
    terms=[]
    veto_codes=[]
    for b in blocks:
        for key in ("gate_id","term_range","trigger_term_ids","execution_rule","weight_priority","hard_block_veto","next_route","source_locator"):
            if key not in b: raise ValueError(f"{b['block_id']} missing {key}")
        lo,hi=b["term_range"]
        if b["trigger_term_ids"] != [f"LOGIC-{i:03d}" for i in range(lo,hi+1)]:
            raise ValueError(f"Trigger IDs do not match range for {b['block_id']}")
        terms.extend(b["trigger_term_ids"])
        veto_codes.append(b["hard_block_veto"]["code"])
        for target in b["next_route"]:
            if target!="SYSTEM_VERIFIED_OUTPUT" and target not in expected:
                raise ValueError(f"Unknown route target {target} in {b['block_id']}")
    if terms != [f"LOGIC-{i:03d}" for i in range(1,176)]:
        raise ValueError("Block ranges must cover global logic IDs 001..175 exactly once in order")
    if len(veto_codes)!=len(set(veto_codes)): raise ValueError("VETO codes must be unique")
    return {"block_count":len(blocks),"term_coverage":len(terms),"veto_count":len(veto_codes),
            "source_status":config["status"],"execution":"CONFIG_VALIDATED_RUNTIME_PARTIAL"}

def main():
    p=argparse.ArgumentParser();p.add_argument("--root",default=".");a=p.parse_args()
    print(json.dumps(validate(Path(a.root).resolve()),ensure_ascii=False,indent=2))
if __name__=="__main__": main()
