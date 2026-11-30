#!/usr/bin/env python3
"""Provenance preflight for RSM briefs. No claim of external fact verification.

This complements audit_brief.py: checking claims rather than just required fields.
It never declares an idea excellent, an external fact true, or rights actually granted.
"""
from __future__ import annotations
import json
import re
import sys
from datetime import date
from pathlib import Path

ALLOWED = {"VERIFIED", "SOURCE_REPORTED", "OBSERVED_ONCE", "INFERRED", "PROPOSED", "UNVERIFIED", "BLOCKED"}
BAD_SOURCE = re.compile(r"(示例|模拟|假设|虚构|编造|待提供|待核实|待确认|样例|placeholder|dummy|test[ -]?fixture)", re.I)
HIGH_RISK = {"指定", "国家级", "元首", "官方", "联合国", "获奖", "销量", "成交", "毛利", "首创"}  # "外交茶叙"单独是定位词，不是外事官方背书
ATTRIBUTION_MARKERS = ("品牌手册", "手册写", "手册提出", "手册称", "资料显示", "根据", "报道", "文件中", "方案提出")
PROPOSAL_MARKERS = re.compile(r"(?:优化方向|调整方向|品牌规划|策划方向|规划|建议|拟议|待实施|提出.{0,12}方向|产品设计优化)")
DONE_MARKERS = re.compile(r"(?:已经|已完成|已实施|已落地|现已|正式采用|已经全部|已把|已将|已转投|已替换)")
FOUNDER_QUOTE_MARKERS = re.compile(r"(?:李可明|李老师|创始人).{0,8}(?:说|表示|原话|讲过|认为)")


def preflight(brief: dict) -> dict:
    blocks, rework, flags = [], [], []
    evs = brief.get("evidence")
    if not isinstance(evs, list) or not evs:
        blocks.append("没有可追溯来源条目")
        evs = []
    for i, ev in enumerate(evs, 1):
        if not isinstance(ev, dict):
            blocks.append(f"来源{i}非对象")
            continue
        status = ev.get("status")
        source = str(ev.get("source") or "").strip()
        identifier = str(ev.get("source_id") or "").strip()
        observed = str(ev.get("observed_at") or "").strip()
        if status not in ALLOWED:
            blocks.append(f"来源{i}证据等级无效")
        if not source:
            blocks.append(f"来源{i}缺来源说明")
        if status == "VERIFIED":
            if BAD_SOURCE.search(source + " " + identifier):
                blocks.append(f"来源{i}用模拟/待核实文本冒充已核实")
            if not identifier or not observed:
                blocks.append(f"来源{i}自称VERIFIED却缺可回查编号或核验日期")
            elif observed:
                try:
                    date.fromisoformat(observed)
                except ValueError:
                    blocks.append(f"来源{i}核验日期格式无效，应为YYYY-MM-DD")
        elif status in {"UNVERIFIED", "BLOCKED", "INFERRED", "PROPOSED"}:
            flags.append(f"来源{i}尚不足以单独支撑公开事实宣称")
        if source and BAD_SOURCE.search(source):
            flags.append(f"来源{i}是模拟或待核实材料")

    stage = str(brief.get("stage") or "CONCEPT").upper()
    publish_claims = brief.get("publish_claims") or []
    if not isinstance(publish_claims, list):
        blocks.append("publish_claims必须是列表")
        publish_claims = []
    for j, claim in enumerate(publish_claims, 1):
        if not isinstance(claim, dict) or not str(claim.get("text") or "").strip():
            blocks.append(f"宣传主张{j}缺具体句子")
            continue
        ids = claim.get("evidence_ids") or []
        if not isinstance(ids, list) or not ids:
            blocks.append(f"宣传主张{j}没有对应来源编号")
        elif any(not isinstance(k, int) or k<1 or k>len(evs) for k in ids):
            blocks.append(f"宣传主张{j}引用的来源编号无效")
        else:
            unsupported = [k for k in ids if isinstance(evs[k-1], dict) and evs[k-1].get('status') in {"UNVERIFIED","BLOCKED","INFERRED","PROPOSED"}]
            if unsupported:
                blocks.append(f"宣传主张{j}依赖非事实级证据：{unsupported}")
        # Distinguish "a source says it plans X" from "X has happened".
        # A document being real does not verify that its proposal was implemented.
        kind = claim.get("claim_kind")
        claim_kinds = {"document_attribution", "current_completed_action", "current_result", "attributed_founder_quote", "other_fact"}
        if kind not in claim_kinds:
            blocks.append(f"宣传主张{j}缺事实类型：不能把手册提案自动写成已实施")
        if kind in {"current_completed_action", "current_result", "attributed_founder_quote"}:
            if not claim.get("claim_verification_record"):
                blocks.append(f"宣传主张{j}把当前行为/结果当事实，缺针对该主张的独立核查记录")
            if any(isinstance(evs[k-1], dict) and evs[k-1].get('status') != 'VERIFIED' for k in ids if isinstance(k,int) and 1<=k<=len(evs)):
                blocks.append(f"宣传主张{j}所引来源尚未直接核验当前已发生的事实")
        text = str(claim.get("text") or "")
        source_texts = " ".join(str(evs[k-1].get("source", "")) for k in ids if isinstance(k,int) and 1<=k<=len(evs) and isinstance(evs[k-1],dict))
        if kind == 'document_attribution':
            if not claim.get('attribution_in_copy') or not any(marker in text for marker in ATTRIBUTION_MARKERS):
                blocks.append(f"宣传主张{j}是来源转述，但正文没有可见的手册/报道归属（不能仅凭布尔标记放行）")
            if PROPOSAL_MARKERS.search(source_texts) and DONE_MARKERS.search(text):
                blocks.append(f"宣传主张{j}的手册来源是计划/优化方向，不能改写成已经实施的事实")
            if FOUNDER_QUOTE_MARKERS.search(text) and not claim.get('founder_quote_original_source_id'):
                blocks.append(f"宣传主张{j}将手册内容改作李可明本人的话，缺独立原声出处")
        if kind in {'current_completed_action','current_result'} and PROPOSAL_MARKERS.search(source_texts):
            blocks.append(f"宣传主张{j}引用的是计划/优化方向，不足以支持已经实施/形成结果的主张")
        if any(kw in text for kw in HIGH_RISK) and not claim.get("high_risk_review_record"):
            blocks.append(f"宣传主张{j}含高风险称号、业绩或官方背书，缺专项核查记录")
    if brief.get("product_selling_claim") and brief.get("product_sellable_verified") is not True:
        blocks.append("带有现货购买承诺但未核对可售状态")
    if brief.get("founder_quote") and not brief.get("founder_quote_original_source_id"):
        blocks.append("声称李可明原话但未提供原声编号")
    if brief.get("real_world_event_as_fact") and not brief.get("event_source_id"):
        blocks.append("真实事件被写成既成事实但没有证据编号")
    if brief.get("fictional_test_fixture") is True:
        blocks.append("此样例是测试虚构情境，不得直接发布或通过真人事实验收")
    if stage in {"SCRIPT", "DIRECT", "PUBLISH"} and brief.get("rights_status") == "PENDING":
        blocks.append("当前阶段素材授权未落实")
    if not brief.get("brand_substitution_review"):
        rework.append("缺少去品牌名后是否仍然成立的具体评审")
    if not brief.get("audience_specific_payoff"):
        rework.append("缺少具体观众收获的核查")
    if not brief.get("filmable_proof"):
        rework.append("缺少可拍实物/声音/动作与事实主张的逐项对应")
    if blocks:
        status = "HOLD_SOURCE_OR_RIGHTS"
    elif rework:
        status = "REWORK_CREATIVE_PREVIEW"
    else:
        status = "READY_FOR_EDITORIAL_REVIEW_NOT_VERIFIED"
    return {"status": status, "blocks": blocks, "rework": rework, "flags": flags,
            "disclaimer": "只查结构及明显矛盾；VERIFIED标签和日期由输入者声明，不能证明外部事实真实。创意质量和人物口吻必须独立专业复审。"}


def main():
    p=Path(sys.argv[1])
    print(json.dumps(preflight(json.loads(p.read_text(encoding="utf-8"))), ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
