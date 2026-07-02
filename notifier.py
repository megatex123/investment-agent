import logging
from datetime import datetime, timezone, timedelta

from telegram_utils import send_message

log = logging.getLogger(__name__)

MYT = timezone(timedelta(hours=8))
SEP = '─' * 22


def _fmt_change(pct, label='') -> str:
    if pct is None:
        return 'N/A'
    arrow = '▲' if pct >= 0 else '▼'
    sign  = '+' if pct >= 0 else ''
    return f'{arrow} {sign}{pct:.2f}% {label}'.strip()


def send_daily_report(products: list[dict]) -> None:
    now   = datetime.now(MYT).strftime('%Y-%m-%d %H:%M MYT')
    lines = [
        '📊 Top 3 ETF Tracker Report',
        f'🕐 {now}',
        SEP,
    ]
    for p in products:
        price = f"RM{p['price']:.4f}" if p['price'] else 'N/A'
        daily = _fmt_change(p.get('daily_change'), '(1D)')
        ytd   = _fmt_change(p.get('ytd_change'), '(YTD)')
        lines += [
            f"📈 {p['name']} ({p['code']})",
            f"   💰 {price}  {daily}",
            f"   📅 YTD: {ytd}",
            f"   ℹ️ {p['description']}",
            '',
        ]
    lines += [
        SEP,
        '⚠️ Data for information only. Not investment advice.',
        '🌐 dashboard.percubaan.com',
    ]
    send_message('\n'.join(lines))


def send_weekly_report(products: list[dict]) -> None:
    now   = datetime.now(MYT).strftime('%Y-%m-%d')
    lines = [
        '📊 Weekly ETF Tracker Summary',
        f'📅 Week of {now}',
        SEP,
    ]
    for p in products:
        price = f"RM{p['price']:.4f}" if p['price'] else 'N/A'
        ytd   = _fmt_change(p.get('ytd_change'), '(YTD)')
        lines.append(f"• {p['name']}: {price}  {ytd}")
    lines += [
        SEP,
        '⚠️ For information only. Not investment advice.',
    ]
    send_message('\n'.join(lines))


def send_startup() -> None:
    names = ', '.join(['KLCI ETF', 'MyETF Dow Jones', 'CIMB FTSE Asean 40'])
    send_message(
        f'🤖 ETF Tracker Online\n'
        f'{SEP}\n'
        f'📊 Tracking: {names}\n'
        f'⏰ Daily report: 8:00am MYT\n'
        f'⚠️ Market data only — not investment advice\n'
        f'🌐 dashboard.percubaan.com'
    )
