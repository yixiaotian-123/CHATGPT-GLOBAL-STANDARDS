#!/usr/bin/env python3
"""High-risk editorial flags, not AI authorship detection or creative quality scoring."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

FLAGS = {
  "抽象口号": ["重新定义", "赋能", "承载", "唤醒", "诠释", "致敬", "让世界看见"],
  "空心形容": ["极致", "高级", "独特", "温润", "有温度", "有力量", "文化底蕴"],
  "套路句式": ["不仅", "更是", "而是", "真正的"],
  "假口语风险": ["说真的", "我一直相信", "你知道吗", "有人问我"],
}

def audit(text: str) -> dict:
    sentences = [x.strip() for x in re.split(r"(?<=[。！？!?；;\n])",text) if x.strip()]
    hits=[]
    for index,sentence in enumerate(sentences,1):
        triggers={kind:[word for word in words if word in sentence] for kind,words in FLAGS.items()}
        triggers={k:v for k,v in triggers.items() if v}
        if re.search(r"从.{1,30}到.{1,30}",sentence): triggers["套路句式"] = triggers.get("套路句式", []) + ["从…到…"]
        if re.search(r"不是.{1,30}而是",sentence): triggers["套路句式"] = triggers.get("套路句式", []) + ["不是…而是…"]
        if triggers or sentence.count("？")+sentence.count("?")>1:
            if sentence.count("？")+sentence.count("?")>1: triggers["连环反问"]= ["多问号"]
            hits.append({"sentence":index,"text":sentence,"flags":triggers})
    return {"status":"EDITOR_REVIEW_REQUIRED" if hits else "NO_LEXICAL_FLAGS_NOT_A_PASS", "hits":hits, "disclaimer":"仅提示审稿线索，不检测作者身份，不证明原创性、真实性或自然度。"}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("file",type=Path)
    args=parser.parse_args()
    print(json.dumps(audit(args.file.read_text(encoding="utf-8")),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
