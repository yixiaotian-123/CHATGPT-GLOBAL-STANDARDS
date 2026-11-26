#!/usr/bin/env python3
"""Deterministic preflight for structured creative briefs.

This checks missing evidence and declared constraints; it DOES NOT decide originality,
film quality, truthfulness of claimed facts, or commercial success. Human review remains mandatory.
"""
import json
import pathlib
import sys

VALID_STATES = {'VERIFIED', 'SOURCE_REPORTED', 'OBSERVED_ONCE', 'INFERRED', 'PROPOSED', 'UNVERIFIED', 'BLOCKED'}


def preflight(b):
    problems=[]
    blocking=[]
    def require(key, msg):
        if not b.get(key): problems.append(msg)
    for key,msg in [
      ('account', '必须说明品牌号还是李可明个人号'),
      ('current_anchor','缺当期事实或真实对象'),
      ('audience','缺具体目标观众'),
      ('viewer_payoff','未说明陌生观众究竟获得什么'),
      ('creative_premise','没有发生什么/观众经历什么的完整创意'),
      ('commercial_job','没有明确的购买/信任/合作任务')]: require(key,msg)
    if not isinstance(b.get('narrative_beats'),list) or len(b.get('narrative_beats',[])) < 3:
        problems.append('缺完整推进，不能只有标题和主题')
    moments=b.get('filmable_moments',[])
    if not isinstance(moments,list) or len(moments)<3 or any(not isinstance(x,dict) or not x.get('action') for x in moments):
        problems.append('至少需要3个包含可拍行为的声画瞬间')
    evidence=b.get('evidence',[])
    if not evidence or not isinstance(evidence,list):
        blocking.append('没有任何可追溯证据')
    else:
        for idx, ev in enumerate(evidence):
            if not isinstance(ev,dict) or ev.get('status') not in VALID_STATES or not ev.get('source'):
                blocking.append(f'证据{idx+1}缺来源或状态')
    if b.get('claims_unverified_as_fact'):
        blocking.append('未经核验的宣传性说法被写成事实')
    if b.get('rights_status') not in ('VERIFIED','PENDING','NOT_NEEDED'):
        blocking.append('授权状态未明确')
    elif b['rights_status']=='PENDING' and b.get('stage') in ['SCRIPT','DIRECT','PUBLISH']:
        blocking.append('制作/发布阶段必要素材授权仍待确认')
    if b.get('generic_template'):
        blocking.append('已知属于任何品牌都能套用的普通选题')
    if b.get('history_only') and not b.get('current_relevance_verified'):
        blocking.append('只有历史报道，没有已验证的当下关系')
    if b.get('invented_scenes_or_testimonials'):
        blocking.append('存在虚构人物、事件或客户证言')
    if b.get('sales_claim') and b.get('product_sellable_verified') != True:
        blocking.append('含购买承诺但商品可售状态没有核验')
    if blocking: status='HOLD_OR_REJECT'
    elif problems: status='REWORK'
    else: status='READY_FOR_HUMAN_REVIEW'
    return {'status':status,'hard_blocks':blocking,'missing_creative_elements':problems,
        'note':'结构门槛自动检查，不判断创意是否高级；READY不等于批准制作。'}


def main():
    if len(sys.argv)<2:
        print('usage: audit_brief.py /path/to/brief.json');sys.exit(2)
    b=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
    result=preflight(b)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if result['status']=='READY_FOR_HUMAN_REVIEW':sys.exit(0)
    elif result['status']=='REWORK':sys.exit(1)
    else:sys.exit(2)

if __name__=='__main__':main()
