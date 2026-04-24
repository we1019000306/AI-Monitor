"""多格式数据适配器"""
import os, json, csv, chardet
from typing import List, Dict

class DataAdapter:
    SUPPORTED = (".json", ".csv", ".txt", ".xlsx", ".xls")

    def __init__(self, bus=None):
        self._bus = bus
        self._cache: Dict[str, List] = {}

    def load(self, path: str) -> List[Dict]:
        if path in self._cache: return self._cache[path]
        if not os.path.exists(path): return []
        ext = os.path.splitext(path)[1].lower()
        try:
            if ext == ".json": data = self._load_json(path)
            elif ext == ".csv": data = self._load_csv(path)
            elif ext == ".txt": data = self._load_txt(path)
            elif ext in (".xlsx", ".xls"): data = self._load_excel(path)
            else: return []
            self._cache[path] = data
            print(f"[Adapter] {path} ({len(data)} 条)")
            return data
        except Exception as e:
            print(f"[Adapter] 加载失败 {path}: {e}")
            return []

    def _detect_encoding(self, path: str) -> str:
        with open(path, "rb") as f:
            return chardet.detect(f.read(10000)).get("encoding", "utf-8")

    def _load_json(self, path: str) -> List[Dict]:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else [data]

    def _load_csv(self, path: str) -> List[Dict]:
        enc = self._detect_encoding(path)
        with open(path, "r", encoding=enc) as f:
            sample = f.read(5000)
        for d in [",", ";", "\t", "|"]:
            if sample.count(d) > 0: delimiter = d; break
        else: delimiter = ","
        reader = csv.DictReader(open(path, "r", encoding=enc), delimiter=delimiter)
        return list(reader)

    def _load_txt(self, path: str) -> List[Dict]:
        enc = self._detect_encoding(path)
        with open(path, "r", encoding=enc) as f:
            lines = [l.strip() for l in f if l.strip()]
        if not lines: return []
        headers = lines[0].split()
        return [dict(zip(headers, l.split())) for l in lines[1:] if len(l.split()) >= len(headers)]

    def _load_excel(self, path: str) -> List[Dict]:
        import pandas as pd
        return pd.read_excel(path).to_dict("records")

    def reload(self, path: str) -> List[Dict]:
        self._cache.pop(path, None)
        return self.load(path)
