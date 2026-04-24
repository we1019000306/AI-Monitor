"""数据解析器"""
import pandas as pd
from typing import List, Dict

def parse(path: str) -> List[Dict]:
    df = pd.read_excel(path, header=None, dtype=str)
    items = []
    for i, row in df.iterrows():
        vals = [str(v).strip() for v in row.values if str(v).strip() not in ("", "nan")]
        if len(vals) >= 2:
            item = {}
            if vals[0].isdigit() and len(vals[0]) >= 4:
                item["drill_code"] = vals[0]
            for v in vals:
                if "m" in v and any(c.isdigit() for c in v):
                    item["current_depth"] = v.replace("m", "").strip()
            if len(item) >= 2:
                items.append(item)
    return items
