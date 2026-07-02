import logging
import time
from datetime import datetime, timezone
from typing import Optional

import yfinance as yf

from config import TRACKED_PRODUCTS

log = logging.getLogger(__name__)

CACHE_TTL = 15 * 60  # 15 minutes

_price_cache:  dict[str, tuple[Optional[float], float]] = {}
_change_cache: dict[str, tuple[Optional[float], float]] = {}
_ytd_cache:    dict[str, tuple[Optional[float], float]] = {}


def _ticker(code: str) -> yf.Ticker:
    return yf.Ticker(code)


def get_price(code: str) -> Optional[float]:
    now = time.time()
    if code in _price_cache:
        val, ts = _price_cache[code]
        if now - ts < CACHE_TTL:
            return val
    try:
        info  = _ticker(code).fast_info
        price = info.get('last_price') or info.get('previous_close')
        _price_cache[code] = (price, now)
        return price
    except Exception as e:
        log.error('Price fetch failed %s: %s', code, e)
        return None


def get_daily_change(code: str) -> Optional[float]:
    now = time.time()
    if code in _change_cache:
        val, ts = _change_cache[code]
        if now - ts < CACHE_TTL:
            return val
    try:
        info = _ticker(code).fast_info
        last = info.get('last_price')
        prev = info.get('previous_close')
        pct  = ((last - prev) / prev * 100) if last and prev and prev != 0 else None
        _change_cache[code] = (pct, now)
        return pct
    except Exception as e:
        log.error('Daily change fetch failed %s: %s', code, e)
        return None


def get_ytd_change(code: str) -> Optional[float]:
    now = time.time()
    if code in _ytd_cache:
        val, ts = _ytd_cache[code]
        if now - ts < CACHE_TTL:
            return val
    try:
        t = _ticker(code)
        hist = t.history(period='ytd')
        if hist.empty:
            _ytd_cache[code] = (None, now)
            return None
        first = float(hist['Close'].iloc[0])
        last  = float(hist['Close'].iloc[-1])
        pct   = ((last - first) / first * 100) if first != 0 else None
        _ytd_cache[code] = (pct, now)
        return pct
    except Exception as e:
        log.error('YTD fetch failed %s: %s', code, e)
        return None


def fetch_all_products() -> list[dict]:
    results = []
    for name, p in TRACKED_PRODUCTS.items():
        code       = p['code']
        price      = get_price(code)
        daily_chg  = get_daily_change(code)
        ytd_chg    = get_ytd_change(code)
        results.append({
            'name':        name,
            'code':        code,
            'description': p['description'],
            'price':       price,
            'daily_change': daily_chg,
            'ytd_change':  ytd_chg,
        })
        time.sleep(0.3)
    return results
