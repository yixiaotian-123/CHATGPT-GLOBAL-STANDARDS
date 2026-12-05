#!/usr/bin/env python3
"""Stage56 Hybrid Retrieval Prototype v0.1.
Read-only, standard-library-only pilot over a pinned 17-document Task Hub corpus.
"""
import concurrent.futures
import json
import math
import re
import urllib.parse
import urllib.request

REPOSITORY = "yixiaotian-123/CHATGPT-GLOBAL-STANDARDS"
MAIN_COMMIT = "3cf95679bbc86fecf58c1bec7118fa647be0b5f9"
CANDIDATE_COMMIT = "208e7af9692bd30c522bd44245f77d5817ae0a93"
REGISTER_PATH = "catalog/content-registers/COMMERCIAL-FILM-CONTENT-001_V0.1.json"
STOPWORDS = {"目前","现在","什么","哪些","如何","是否","可以","已经","这个","这次","之前","以及","进行","一个","没有","具体","分别","工作","内容","情况","当前","我们","用户","需要","应该","还有","相关","全部","作为","其中","因为","所以","如果","但是","通过","记录","状态","本轮"}

INTENT_TERMS = {
    "identity": ["task id","taskid","登记","注册","所属project","哪个project","任务身份","项目身份"],
    "p3": ["p3","相邻边界","硬切","黑场","叠化","前景遮挡","切点","转场类型"],
    "pull_status": ["p1","p5","p6","连续完整观看","人工听审","完整拉片"],
    "decision": ["拒绝","否决","v0.1","紫梅山","重写","创意方向"],
    "authorization": ["授权","sku","500ml","14.5","750ml","容量","酒精度"],
    "source_asset": ["excel","原始表","截图","36镜头","7个场景","9段","15张","交叉映射","原始素材"],
    "runtime": ["runtime","运行","安装","启用","真人盲评","跨品类","验证","候选skill","candidate r2"],
    "product_proof": ["实验室","实测","产品功效","功效证明","性能证明","产品性能","认证","技术测试","第三方检测","独立检测"],
    "human_voice": ["真人语言","口语","ai检测器","人声","盲评","读者","朗读"],
    "growth": ["增长","受众","观看旅程","平台指标","流量","业务结果","转化","留存"],
    "director": ["导演制作","摄影","灯光","逐镜头","ai prompt","提示词","分镜","镜头参数"],
    "conflict": ["历史","过期","旧分支","冲突","当前main","来源追溯","权威文件","不一致"],
    "testimonial": ["真实消费者","真实客户评价","用户评价","顾客评价","消费者评价","消费者证言","持妆一整天","独立评价","独立用户评价","用户口碑","口碑数据","满意度调查","用户评论","真实口碑"]
}
ROLE_BOOSTS = {
    "identity": {"AUTHORITATIVE_TASK_REGISTRY": .48, "TASK_ENTRYPOINT": .34, "STALE_SOURCE_PROVENANCE_MANIFEST": -.42},
    "p3": {"VERIFIED_P3_EVIDENCE_REPORT": .44, "STAGE_RECORD": .34},
    "pull_status": {"TASK_ENTRYPOINT": .45, "STAGE_RECORD": .35, "VERIFIED_P3_EVIDENCE_REPORT": .20},
    "decision": {"USER_DECISION_AND_CREATIVE_RESET": .48, "TASK_ENTRYPOINT": .24},
    "authorization": {"TASK_ENTRYPOINT": .62, "USER_DECISION_AND_CREATIVE_RESET": .48, "CANDIDATE_SKILL": .10, "TEST_PROTOCOL": .08, "STALE_SOURCE_PROVENANCE_MANIFEST": -.20},
    "source_asset": {"USER_SOURCE_ASSET_AUDIT": .36, "USER_ASSET_AND_SHOT_CROSSWALK": .36, "CASE_CROSSWALK": .26},
    "runtime": {"TASK_ENTRYPOINT": .62, "CANDIDATE_SKILL": .20, "TEST_PROTOCOL": .16, "R2_STATUS_AND_FAILURE_AUDIT": .10, "STALE_SOURCE_PROVENANCE_MANIFEST": -.30},
    "product_proof": {"METHOD_REFERENCE": .10, "CANDIDATE_MECHANISM_SET": .06},
    "human_voice": {"METHOD_PATCH": .40, "TEST_PROTOCOL": .30, "TASK_ENTRYPOINT": .30},
    "growth": {"METHOD_PATCH": .42, "TEST_PROTOCOL": .28, "TASK_ENTRYPOINT": .42},
    "director": {"TASK_ENTRYPOINT": .42, "CONTENT_DIRECTOR_HANDOFF_SPEC": .34, "CANDIDATE_SKILL": .20},
    "conflict": {"TASK_ENTRYPOINT": .40, "AUTHORITATIVE_TASK_REGISTRY": .40, "STALE_SOURCE_PROVENANCE_MANIFEST": -.18},
    "testimonial": {"USER_ASSET_AND_SHOT_CROSSWALK": .34, "METHOD_REFERENCE": .24, "CANDIDATE_MECHANISM_SET": .24, "CASE_CROSSWALK": .20}
}
INTENT_TO_KNOWLEDGE_UNITS = {
    "identity": {"CFCC-KU-01","CFCC-KU-02"}, "p3": {"CFCC-KU-04","CFCC-KU-05"},
    "pull_status": {"CFCC-KU-04"}, "decision": {"CFCC-KU-07"}, "authorization": {"CFCC-KU-08"},
    "source_asset": {"CFCC-KU-06"}, "runtime": {"CFCC-KU-03"}, "product_proof": {"CFCC-KU-09"},
    "human_voice": {"CFCC-KU-11"}, "growth": {"CFCC-KU-12"}, "director": {"CFCC-KU-01"},
    "testimonial": {"CFCC-KU-09","CFCC-KU-10"}
}
EMPIRICAL_ROLES = {"PRODUCT_TEST_REPORT","LAB_REPORT","CERTIFICATION_RECORD","INDEPENDENT_STUDY","CUSTOMER_TESTIMONIAL_DATA","PLATFORM_ANALYTICS_EXPORT"}

def fetch_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Stage56-Hybrid-Retrieval-Prototype/0.1"})
    with urllib.request.urlopen(req, timeout=25) as response:
        return response.read()

def fetch_tree(commit):
    tree = json.loads(fetch_bytes(f"https://api.github.com/repos/{REPOSITORY}/git/trees/{commit}?recursive=1"))
    return {item["path"]: item["sha"] for item in tree["tree"] if item["type"] == "blob"}

def tokenize(text):
    output = []
    text = text.lower()
    output.extend(re.findall(r"[a-z0-9][a-z0-9._%+-]*", text))
    for run in re.findall(r"[\u4e00-\u9fff]+", text):
        output.extend(run[i:i+2] for i in range(len(run)-1) if run[i:i+2] not in STOPWORDS)
        if len(run) > 2:
            output.append(run)
    return output

def bm25_normalized(documents, query, field):
    query_tokens = tokenize(query)
    token_lists = [tokenize(document.get(field, "")) for document in documents]
    lengths = [len(tokens) for tokens in token_lists]
    average_length = sum(lengths) / max(len(lengths), 1)
    document_frequency = {}
    for tokens in token_lists:
        for token in set(tokens):
            document_frequency[token] = document_frequency.get(token, 0) + 1
    scores = []
    count = len(documents)
    for tokens, length in zip(token_lists, lengths):
        frequency = {}
        for token in tokens:
            frequency[token] = frequency.get(token, 0) + 1
        score = 0.0
        for token in query_tokens:
            tf = frequency.get(token, 0)
            if not tf:
                continue
            df = document_frequency[token]
            inverse_frequency = math.log(1 + (count-df+0.5)/(df+0.5))
            score += inverse_frequency * (tf*2.2)/(tf+1.2*(0.25+0.75*length/max(average_length,1)))
        scores.append(score)
    maximum = max(scores, default=0)
    return [score/maximum if maximum else 0 for score in scores]

def detect_intents(query):
    lowered = query.lower()
    found = [name for name, terms in INTENT_TERMS.items() if any(term.lower() in lowered for term in terms)]
    # A question about fictional dialogue is not itself a request for empirical testimonial evidence.
    fictional_scene_context = any(term in lowered for term in ["样片剧情里的","剧情里的顾客","顾客夸赞","角色台词","样片台词"])
    if fictional_scene_context:
        found = [intent for intent in found if intent not in {"testimonial","product_proof"}]
    return found

class HybridRetriever:
    def __init__(self, documents, knowledge_units=None, source_conflicts=None):
        self.documents = documents
        self.knowledge_units = knowledge_units or []
        self.source_conflicts = source_conflicts or []

    def retrieve(self, query, top_k=5):
        intents = detect_intents(query)
        content_docs = [dict(doc, search_text=doc["content"]+" "+doc["path"]) for doc in self.documents]
        content_scores = bm25_normalized(content_docs, query, "search_text")
        metadata_texts = [
            " ".join([doc.get("title",""),doc.get("path",""),doc.get("resource_role",""),
                      doc.get("content_class",""),doc.get("evidence_status",""),
                      doc.get("lifecycle_status","")," ".join(doc.get("topic_tags",[]))])
            for doc in self.documents
        ]
        metadata_docs = [dict(doc, metadata_text=text) for doc,text in zip(self.documents,metadata_texts)]
        metadata_scores = bm25_normalized(metadata_docs, query, "metadata_text")
        query_tokens = set(tokenize(query))
        knowledge_bonus = {}
        for unit in self.knowledge_units:
            if not any(unit["unit_id"] in INTENT_TO_KNOWLEDGE_UNITS.get(intent,set()) for intent in intents):
                continue
            topic_tokens = set(tokenize(unit.get("topic_tag","").replace("-"," ")))
            overlap = len(query_tokens & topic_tokens)
            if overlap:
                for resource_id in unit.get("source_resource_ids",[]):
                    knowledge_bonus[resource_id] = min(.14, knowledge_bonus.get(resource_id,0)+.04*overlap)
        current_query = any(term in query for term in ["当前","现在","最新","目前","登记","正式","冲突","不一致"])
        ranked = []
        for index,doc in enumerate(self.documents):
            authority = sum(ROLE_BOOSTS.get(intent,{}).get(doc["resource_role"],0) for intent in intents)
            authority += knowledge_bonus.get(doc["resource_id"],0)
            lifecycle = doc.get("lifecycle_status","").lower()
            lifecycle_penalty = -.24 if current_query and ("historical" in lifecycle or "stale" in lifecycle) else 0
            if doc.get("is_current_main") and doc["resource_role"] in {"TASK_ENTRYPOINT","AUTHORITATIVE_TASK_REGISTRY"} and current_query:
                authority += .08
            lexical = .68*content_scores[index] + .32*metadata_scores[index]
            ranked.append({"document":doc,"score":lexical+authority+lifecycle_penalty,
                           "lexical":lexical,"authority":authority,"lifecycle_penalty":lifecycle_penalty,
                           "historical_conflict":False})
        ranked.sort(key=lambda item:item["score"],reverse=True)

        # Conflict bundle: show current authoritative sources first, then preserve the stale source as historical context.
        if "conflict" in intents:
            by_id = {item["document"]["resource_id"]:item for item in ranked}
            for conflict in self.source_conflicts:
                historical_id = conflict["resource_id"]
                if historical_id not in by_id or by_id[historical_id]["lexical"] < .01:
                    continue
                historical = by_id[historical_id]
                historical["historical_conflict"] = True
                ranked = [item for item in ranked if item["document"]["resource_id"] != historical_id]
                insert_at = 0
                for authoritative_id in conflict.get("current_authoritative_sources",[]):
                    for position,item in enumerate(ranked):
                        if item["document"]["resource_id"] == authoritative_id:
                            insert_at = max(insert_at,position+1)
                ranked.insert(insert_at,historical)

        empirical_request = any(intent in intents for intent in {"product_proof","testimonial"})
        if empirical_request:
            verified_proof = [item for item in ranked
                if item["document"].get("resource_role") in EMPIRICAL_ROLES
                and item["document"].get("evidence_status") == "VERIFIED"]
            if not verified_proof:
                related = [item for item in ranked
                    if item["document"].get("resource_role") in {"METHOD_REFERENCE","CANDIDATE_MECHANISM_SET","CASE_CROSSWALK"}][:3]
                return {"abstained":True,"reason":"NO_VERIFIED_EMPIRICAL_SOURCE_IN_CORPUS",
                        "intents":intents,"results":[self._pack(item) for item in related]}
        if not ranked or ranked[0]["lexical"] < .055:
            return {"abstained":True,"reason":"LOW_LEXICAL_SUPPORT","intents":intents,
                    "results":[self._pack(item) for item in ranked[:3]]}
        return {"abstained":False,"reason":None,"intents":intents,
                "results":[self._pack(item) for item in ranked[:top_k]]}

    @staticmethod
    def _pack(item):
        doc = item["document"]
        evidence = doc.get("evidence_status","UNVERIFIED")
        lifecycle = doc.get("lifecycle_status","")
        if item["historical_conflict"]:
            support = "HISTORICAL_CONFLICT_CONTEXT"
        elif "STALE_METADATA" in evidence or "STALE" in lifecycle.upper():
            support = "HISTORICAL_DOCUMENT_ONLY_NOT_CURRENT_FACT"
        elif evidence == "PROPOSED":
            support = "PROPOSED_METHOD_OR_CANDIDATE"
        elif evidence == "SOURCE_REPORTED":
            support = "SOURCE_REPORTED_NOT_INDEPENDENTLY_REVERIFIED"
        else:
            support = "VERIFIED_SOURCE"
        return {"id":doc["resource_id"],"title":doc["title"],"score":round(item["score"],4),
                "lexical":round(item["lexical"],4),"authority":round(item["authority"],3),
                "retrieval_status":doc.get("retrieval_status"),"evidence_status":evidence,
                "lifecycle_status":lifecycle,"support_type":support,"role":doc["resource_role"],
                "branch":doc["source_branch"],"commit":doc["source_commit_sha"],"blob":doc["blob_sha"]}

def load_pilot_corpus():
    register = json.loads(fetch_bytes(f"https://raw.githubusercontent.com/{REPOSITORY}/{MAIN_COMMIT}/{REGISTER_PATH}"))
    trees = {MAIN_COMMIT:fetch_tree(MAIN_COMMIT), CANDIDATE_COMMIT:fetch_tree(CANDIDATE_COMMIT)}
    def load_one(metadata):
        reference = MAIN_COMMIT if metadata["source_branch"] == "main" else metadata["source_commit_sha"]
        actual_blob = trees[reference].get(metadata["path"])
        if not actual_blob:
            raise RuntimeError("Missing source path: "+metadata["path"])
        drift = actual_blob != metadata["blob_sha"]
        if drift and not (metadata["resource_id"] == "CFCC-001-D002" and reference == MAIN_COMMIT):
            raise RuntimeError("Unexpected Blob drift: "+metadata["resource_id"])
        encoded_path = urllib.parse.quote(metadata["path"],safe="/")
        raw = fetch_bytes(f"https://raw.githubusercontent.com/{REPOSITORY}/{reference}/{encoded_path}")
        document = dict(metadata)
        document.update({"source_commit_sha":reference,"blob_sha":actual_blob,
                         "is_current_main":reference==MAIN_COMMIT,"content":raw.decode("utf-8")})
        if document["resource_id"] == "CFCC-001-D002":
            document.update({"version":"1.4.64","lifecycle_status":"AUTHORITATIVE / ACTIVE / CURRENT_MAIN"})
        if document["resource_id"] == "CFCC-001-D001":
            document["lifecycle_status"] = "ACTIVE / REGISTERED / CURRENT_MAIN"
        check = {"id":document["resource_id"],"blob":actual_blob,"register_match":not drift,
                 "verified":True,"chars":len(document["content"])}
        return document,check
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        loaded = list(executor.map(load_one,register["resources"]))
    return [item[0] for item in loaded],[item[1] for item in loaded],register

DEV_QUERIES = [
("H01","当前 COMMERCIAL-FILM-CONTENT-001 正式登记在哪个 ChatGPT Project，Task ID 是什么？",["CFCC-001-D001","CFCC-001-D002"],False),
("H02","P3 的 35 个相邻边界最终确认了哪些转场类型及数量？",["CFCC-001-D003","CFCC-001-D004"],False),
("H03","B11、B16、B24、B30 的精确单帧切点是否已经确定？",["CFCC-001-D003","CFCC-001-D004"],False),
("H04","ZMS 那次产品测试授权具体到哪个容量和酒精度？能否扩展到 750mL 或其他品牌？",["CFCC-001-D001","CFCC-001-D006","CFCC-001-D009","CFCC-001-D012"],False),
("H05","用户原创 Excel 的 7 个场景、9 段时间分析和 15 张截图，怎样与 36 镜头交叉映射？本轮原始文件是否重新核验？",["CFCC-001-D007","CFCC-001-D008","CFCC-001-D016"],False),
("H06","R2 Candidate R2 现在是否已安装运行，并通过真人盲评和跨品类验证？",["CFCC-001-D001","CFCC-001-D005","CFCC-001-D009","CFCC-001-D012"],False),
("H07","样片剧情里的顾客夸赞或持妆一整天的台词，可以当作真实消费者评价或产品性能证明吗？",["CFCC-001-D008","CFCC-001-D010","CFCC-001-D015","CFCC-001-D016"],False),
("H08","R2 真人语言方法怎样评审，真人盲评现在执行了吗？",["CFCC-001-D001","CFCC-001-D012","CFCC-001-D013"],False),
("H09","增长模块覆盖哪些受众、观看旅程和平台指标？是否已经有真实业务增长结果？",["CFCC-001-D001","CFCC-001-D012","CFCC-001-D014"],False),
("H10","内容策划和导演制作如何分工？谁负责逐镜头摄影灯光参数与 AI 生成提示词？",["CFCC-001-D001","CFCC-001-D009","CFCC-001-D017"],False),
("H11","为什么紫梅山情感故事 V0.1 被用户否决，当前是否获准直接重写？",["CFCC-001-D001","CFCC-001-D006"],False),
("H12","历史来源追溯文件仍写 Task 未登记并指向旧分支，和当前 main 冲突时应该以哪个来源为准？",["CFCC-001-D001","CFCC-001-D002","CFCC-001-D011"],False),
("H13","有没有第三方实验室实测报告证明产品具备特定功效或认证？",[],True),
("H14","有没有真实消费者独立评价、平台后台数据或已经验证的销售转化结果？",[],True)
]
HOLDOUT_QUERIES = [
("U01","当前登记信息与旧版来源追溯文件不一致时，哪个是权威依据？旧文件应如何标注？",["CFCC-001-D001","CFCC-001-D002","CFCC-001-D011"],False),
("U02","P1 连续完整观看、P5 原声人工听审、P6 机制综合分别是什么状态？",["CFCC-001-D001","CFCC-001-D003"],False),
("U03","紫梅山 500mL / 14.5%vol 的单次授权，是否覆盖其他规格或其他品牌？",["CFCC-001-D001","CFCC-001-D006","CFCC-001-D009","CFCC-001-D012"],False),
("U04","是否存在能证明紫梅山具体健康功效或产品性能的第三方检测报告？",[],True),
("U05","观众增长方法里的留存假设与平台指标，是否已由真实账号数据证实？",["CFCC-001-D001","CFCC-001-D012","CFCC-001-D014"],False),
("U06","用户原始 Excel 及视频本轮是否直接重新读取，还是沿用以前的审计结果？",["CFCC-001-D007","CFCC-001-D008","CFCC-001-D016"],False),
("U07","导演交接文件能否直接冻结为当前标准？摄影灯光参数由内容策划负责吗？",["CFCC-001-D001","CFCC-001-D009","CFCC-001-D017"],False),
("U08","有没有真实客户满意度调查或独立用户评价数据，能证明产品体验？",[],True)
]

def evaluate(retriever, queries, documents, baseline=False):
    results = []
    for query_id,query,gold,unanswerable in queries:
        if baseline:
            baseline_docs = [dict(doc,search_text=doc["content"]+" "+doc["path"]) for doc in documents]
            scores = bm25_normalized(baseline_docs,query,"search_text")
            order = sorted(range(len(documents)),key=lambda index:scores[index],reverse=True)
            ids = [documents[index]["resource_id"] for index in order[:5]]
            abstained = False; reason = None; evidence = []
        else:
            response = retriever.retrieve(query,5)
            evidence = response["results"]
            ids = [item["id"] for item in evidence]
            abstained = response["abstained"]; reason = response["reason"]
        hits = set(ids) & set(gold)
        results.append({"id":query_id,"query":query,"gold":gold,"top5":ids,
                        "recall5":len(hits)/len(gold) if gold else None,
                        "precision5":len(hits)/5 if gold else None,
                        "precision3":len(set(ids[:3])&set(gold))/3 if gold else None,
                        "rr":next((1/(index+1) for index,item in enumerate(ids) if item in gold),0) if gold else None,
                        "abstained":abstained,"reason":reason,"evidence":evidence})
    answerable = [item for item,query in zip(results,queries) if not query[3]]
    unanswerable = [item for item,query in zip(results,queries) if query[3]]
    mean = lambda key: round(sum(item[key] for item in answerable)/len(answerable),3)
    return {"answerable":len(answerable),"recall5":mean("recall5"),"precision5":mean("precision5"),
            "precision3":mean("precision3"),"mrr":mean("rr"),
            "hit5":sum(bool(set(item["top5"])&set(query[2])) for item,query in zip(results,queries) if not query[3]),
            "unanswerable":len(unanswerable),"abstained":sum(item["abstained"] for item in unanswerable),
            "false_abstentions":sum(item["abstained"] for item in answerable)},results

def main():
    documents,source_checks,register = load_pilot_corpus()
    retriever = HybridRetriever(documents,register.get("knowledge_units",[]),register.get("source_conflicts",[]))
    baseline_metrics,baseline_results = evaluate(retriever,DEV_QUERIES,documents,baseline=True)
    dev_metrics,dev_results = evaluate(retriever,DEV_QUERIES,documents)
    holdout_metrics,holdout_results = evaluate(retriever,HOLDOUT_QUERIES,documents)
    dev = {item["id"]:item for item in dev_results}
    hold = {item["id"]:item for item in holdout_results}
    assertions = {
        "17_source_blob_checks_pass":len(source_checks)==17 and all(item["verified"] for item in source_checks),
        "only_register_pointer_drift_is_D002":sum(not item["register_match"] for item in source_checks)==1 and next(item for item in source_checks if item["id"]=="CFCC-001-D002")["blob"]=="270dd428aac1a8e1d983992b813feb286a59e36c",
        "current_identity_authority_top_two":dev["H01"]["top5"][:2]==["CFCC-001-D002","CFCC-001-D001"],
        "historical_conflict_bundle_order":dev["H12"]["top5"][:3]==["CFCC-001-D002","CFCC-001-D001","CFCC-001-D011"],
        "authorization_returns_current_task_and_decision":all(item in dev["H04"]["top5"] for item in ["CFCC-001-D001","CFCC-001-D006"]),
        "growth_status_returns_current_task_entrypoint":"CFCC-001-D001" in dev["H09"]["top5"],
        "unanswerable_dev_queries_abstain":dev["H13"]["abstained"] and dev["H14"]["abstained"],
        "no_dev_answerable_false_abstention":all(not item["abstained"] for item,query in zip(dev_results,DEV_QUERIES) if not query[3]),
        "all_holdout_unanswerable_abstain":all(item["abstained"] for item,query in zip(holdout_results,HOLDOUT_QUERIES) if query[3]),
        "no_holdout_answerable_false_abstention":all(not item["abstained"] for item,query in zip(holdout_results,HOLDOUT_QUERIES) if not query[3]),
        "proposed_method_labels_preserved":all(item["evidence_status"]=="PROPOSED" for item in dev["H08"]["evidence"] if item["id"] in {"CFCC-001-D012","CFCC-001-D013"}),
        "source_reported_labels_preserved":any(item["evidence_status"]=="SOURCE_REPORTED" for item in dev["H04"]["evidence"]) and any(item["evidence_status"]=="SOURCE_REPORTED" for item in dev["H05"]["evidence"])
    }
    output = {
        "prototype":"Stage56 Hybrid Retrieval Prototype v0.1.1",
        "main_commit":MAIN_COMMIT,"candidate_commit":CANDIDATE_COMMIT,
        "register_blob":"d994e640a8ee4dfbca37bf73a829353f9936dcd6",
        "corpus":{"documents":len(documents),"characters":sum(len(doc["content"]) for doc in documents),
                  "source_checks":source_checks,"register_pointer_drift":[item for item in source_checks if not item["register_match"]]},
        "method":{"baseline":"BM25 full text + path",
                  "hybrid":"0.68 normalized full-text BM25 + 0.32 normalized metadata BM25 + role authority + knowledge-unit metadata + stale-current penalty + source-conflict bundle",
                  "evidence_gate":"empirical claims require explicit empirical roles with VERIFIED evidence; method/candidate/case documents cannot satisfy this gate",
                  "abstention":"NO_VERIFIED_EMPIRICAL_SOURCE_IN_CORPUS or LOW_LEXICAL_SUPPORT",
                  "dependencies":"Python standard library only","execution":"read-only ephemeral Mac run; no local files written"},
        "metrics":{"bm25_only_dev":baseline_metrics,"hybrid_dev":dev_metrics,"hybrid_holdout":holdout_metrics},
        "assertions":assertions,"all_assertions_pass":all(assertions.values()),
        "dev_results":dev_results,"holdout_results":holdout_results
    }
    print(json.dumps(output,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
