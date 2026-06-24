from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict
import requests

API_URL = "https://open.er-api.com/v6/latest/USD"

_CACHE: Dict[str, Any] = {
    "payload": None,
    "expires_at": datetime.min,
}

_PREVIOUS_RATES: Dict[str, float] = {}

FALLBACK_RATES = {
    "USD/VND": 25420.0,
    "EUR/VND": 27500.0,
    "JPY/VND": 164.2,
    "KRW/VND": 18.5,
    "CNY/VND": 3510.0,
}


def _format_number_vi(value: float) -> str:
    if value >= 1000:
        return f"{value:,.0f}".replace(",", ".")
    return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _status_and_change(pair: str, value: float) -> Dict[str, str]:
    previous = _PREVIOUS_RATES.get(pair)
    if previous is None or previous == 0:
        return {"change": "—", "status": "flat"}

    pct = (value - previous) / previous * 100
    if abs(pct) < 0.005:
        return {"change": "0,00%", "status": "flat"}

    sign = "+" if pct > 0 else ""
    status = "up" if pct > 0 else "down"
    change = f"{sign}{pct:.2f}%".replace(".", ",")
    return {"change": change, "status": status}


def _build_payload_from_api(data: Dict[str, Any]) -> Dict[str, Any]:
    rates = data["rates"]
    vnd = float(rates["VND"])

    pairs = {
        "USD/VND": vnd,
        "EUR/VND": vnd / float(rates["EUR"]),
        "JPY/VND": vnd / float(rates["JPY"]),
        "KRW/VND": vnd / float(rates["KRW"]),
        "CNY/VND": vnd / float(rates["CNY"]),
    }

    formatted_rates = []
    for pair, value in pairs.items():
        meta = _status_and_change(pair, value)
        formatted_rates.append({
            "pair": pair,
            "rate": _format_number_vi(value),
            "raw_rate": round(value, 6),
            "change": meta["change"],
            "status": meta["status"],
        })

    _PREVIOUS_RATES.update(pairs)

    updated_unix = data.get("time_last_update_unix")
    updated_at = (
        datetime.fromtimestamp(updated_unix).strftime("%d/%m/%Y %H:%M")
        if updated_unix
        else datetime.now().strftime("%d/%m/%Y %H:%M")
    )

    return {
        "ok": True,
        "source": "open.er-api.com",
        "updated_at": updated_at,
        "note": "Tỷ giá được quy đổi từ base USD. Cột biến động thể hiện thay đổi so với lần cập nhật trước trong phiên chạy web.",
        "rates": formatted_rates,
    }


def _fallback_payload(error_message: str) -> Dict[str, Any]:
    formatted_rates = []
    for pair, value in FALLBACK_RATES.items():
        formatted_rates.append({
            "pair": pair,
            "rate": _format_number_vi(value),
            "raw_rate": value,
            "change": "demo",
            "status": "flat",
        })

    return {
        "ok": False,
        "source": "Dữ liệu mẫu dự phòng",
        "updated_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "note": f"Không lấy được tỷ giá hiện tại. Web đang dùng dữ liệu mẫu để demo. Lỗi kỹ thuật: {error_message}",
        "rates": formatted_rates,
    }


def get_live_rates(force: bool = False) -> Dict[str, Any]:
    now = datetime.now()
    if not force and _CACHE["payload"] is not None and now < _CACHE["expires_at"]:
        return _CACHE["payload"]

    try:
        response = requests.get(API_URL, timeout=8)
        response.raise_for_status()
        data = response.json()

        if data.get("result") != "success":
            raise RuntimeError(f"API trả về trạng thái: {data.get('result')}")

        payload = _build_payload_from_api(data)
        _CACHE["payload"] = payload
        _CACHE["expires_at"] = now + timedelta(minutes=5)
        return payload

    except Exception as exc:
        payload = _fallback_payload(str(exc))
        _CACHE["payload"] = payload
        _CACHE["expires_at"] = now + timedelta(minutes=2)
        return payload
