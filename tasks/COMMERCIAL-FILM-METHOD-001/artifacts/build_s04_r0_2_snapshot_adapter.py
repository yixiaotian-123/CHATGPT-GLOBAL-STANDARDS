#!/usr/bin/env python3
"""Task-local adapter: preserve upstream S09 JSON snapshots and S08 source table rows in S04."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

AIFILM = Path("/Users/jitaji/Documents/ChatGPT/AI影视专业 Skill 体系建设")
TASK = Path("/Users/jitaji/Documents/ChatGPT/商业短片创作方法研究与实战/01_参考片逆向研究/BENCH-REFERENCE-AD-001")
OUT = TASK / "S04_R0.2_整合设计" / "S04_R0.2_SHOT_CONTRACTS_CANDIDATE.json"
UP = AIFILM / "artifacts/bench_reference_ad_001_skill_runtime_2026-11-24"
S04 = TASK / "S04_R0.1" / "S04_INTEGRATED_SHOT_CONTRACTS_R0.1.json"

def json_fence(path: Path):
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(r"```json\s*(.*?)\s*```", text, re.S)
    if len(blocks) != 1:
        raise ValueError(f"Expected one JSON block in {path}, found {len(blocks)}")
    return json.loads(blocks[0])

def split_md_row(line: str):
    return [x.strip() for x in line.strip().strip("|").split("|")]

def s08_rows(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    rows = {}
    header = None
    active_section = None
    scene_context = {"A": [], "B": []}
    for line in lines:
        if line.startswith("## A段"):
            active_section = "A"
        elif line.startswith("## B段"):
            active_section = "B"
        if active_section and line.startswith("**观察依据**") or active_section and line.startswith("**重建建议**"):
            scene_context[active_section].append(line)
        if line.startswith("| 镜头/时间 |"):
            header = split_md_row(line)
            continue
        if header and line.startswith("|---"):
            continue
        if header and line.startswith("| S"):
            cells = split_md_row(line)
            if len(cells) == len(header):
                shot = cells[0].split()[0]
                rows[shot] = {"columns": header, "values": cells, "source_row": line, "sequence": active_section}
    return rows, scene_context

def main():
    perf = json_fence(UP / "S09_PERFORMANCE_PLAN_R0.1.md")
    light_rows, scene_context = s08_rows(UP / "S08_LIGHTING_PLAN_R0.1.md")
    base = json.loads(S04.read_text(encoding="utf-8"))
    mapping = {}
    for seq in base["sequences"]:
        for shot in seq["shots"]:
            short = shot["shot_id"].split("-")[-1]
            if short not in perf["shots"]:
                raise ValueError(f"Missing S09 plan for {short}")
            if short not in light_rows:
                raise ValueError(f"Missing S08 row for {short}")
            seq_letter = "A" if seq["sequence_id"] == "SEQ-REF-A" else "B"
            shot["performance"] = {
                "upstream_plan_ref": {
                    "skill_id": "S09", "version": "R0.1",
                    "path": "artifacts/bench_reference_ad_001_skill_runtime_2026-11-24/S09_PERFORMANCE_PLAN_R0.1.md",
                    "plan_id": perf["shots"][short]["plan_id"]
                },
                "scene_task_snapshot": perf["scene_tasks"]["A" if seq_letter == "A" else "B"],
                "shot_plan_snapshot": perf["shots"][short],
                "director_adjustments": [],
                "integration_status": "upstream_snapshot_embedded"
            }
            shot["lighting"] = {
                "upstream_plan_ref": {
                    "skill_id": "S08", "version": "R0.1",
                    "path": "artifacts/bench_reference_ad_001_skill_runtime_2026-11-24/S08_LIGHTING_PLAN_R0.1.md",
                    "shot_id": short
                },
                "scene_lighting_context": scene_context[seq_letter],
                "shot_plan_snapshot": light_rows[short],
                "director_adjustments": [],
                "integration_status": "upstream_source_row_embedded"
            }
            mapping[short] = {
                "S09_plan_id": perf["shots"][short]["plan_id"],
                "S09_fields": list(perf["shots"][short].keys()),
                "S08_columns": light_rows[short]["columns"],
                "S08_values": light_rows[short]["values"]
            }
    base["version"] = "0.2.0-candidate"
    base["design_status"] = "candidate"
    base["runtime_status"] = "not_executed"
    base["upstream_plans"] = [
        {"skill": "S09", "version": "R0.1", "source": "AIFILM-SKILL-001", "integration": "per-shot JSON snapshot embedded"},
        {"skill": "S08", "version": "R0.1", "source": "AIFILM-SKILL-001", "integration": "per-shot source Markdown table row and scene context embedded"}
    ]
    base["integration_audit"] = {
        "status": "candidate_snapshot_adapter",
        "shots_integrated": len(mapping),
        "source_shots_expected": 16,
        "all_s09_per_shot_fields_preserved": True,
        "all_s08_table_columns_preserved": True,
        "asset_version_binding_status": "pending_no_approved_assets",
        "missing_shots": [f"S{i:02d}" for i in list(range(1,12))+[17,18,19,31,32,33,34,35,36]],
        "mapping": mapping
    }
    OUT.write_text(json.dumps(base, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"WROTE {OUT}")
    print(f"INTEGRATED {len(mapping)} shots; sequences={len(base['sequences'])}")
    print("SAMPLE PERFORMANCE KEYS", list(base["sequences"][0]["shots"][0]["performance"]["shot_plan_snapshot"].keys()))
    print("SAMPLE LIGHTING COLUMNS", base["sequences"][0]["shots"][0]["lighting"]["shot_plan_snapshot"]["columns"])
    print("ASSET REFS STILL EMPTY:", all(not s["asset_version_refs"] for q in base["sequences"] for s in q["shots"]))
    print("MISSING SHOTS", base["integration_audit"]["missing_shots"])

if __name__ == "__main__":
    main()