"""JoinQuant 数据接口客户端（简化版）。

参考文档：https://www.joinquant.com/help/api/doc?name=JQDatadoc&id=9903
"""

import requests
from typing import Any, Dict, Optional

API_URL = "https://dataapi.joinquant.com/apis"


class JoinQuantClient:
    def __init__(self, token: str):
        self.token = token

    def _post(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        payload = {**payload, "token": self.token}
        resp = requests.post(API_URL, json=payload, timeout=15)
        resp.raise_for_status()
        return resp.json()

    def get_price(
        self,
        code: str,
        count: int = 100,
        unit: str = "1d",
        fields: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """获取行情数据。

        - code: 期货/现货品种代码（如 CL0、AU0）
        - count: 返回的数据条数
        - unit: 数据周期，常见 "1d"（日线）、"1h"（小时线）等
        - fields: 需要的字段（逗号分隔），如 "date,open,high,low,close,volume"
        - start_date/end_date: 可选的开始/结束日期（格式 YYYY-MM-DD）
        """

        payload: Dict[str, Any] = {
            "method": "get_price",
            "code": code,
            "count": count,
            "unit": unit,
        }

        if fields:
            payload["fields"] = fields
        if start_date:
            payload["start_date"] = start_date
        if end_date:
            payload["end_date"] = end_date

        return self._post(payload)
