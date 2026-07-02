import logging
from zoneinfo import ZoneInfo

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

import notifier
from fetcher import fetch_all_products

log    = logging.getLogger(__name__)
MYT_TZ = ZoneInfo('Asia/Kuala_Lumpur')


def job_daily_report():
    try:
        log.info('Running daily ETF report')
        products = fetch_all_products()
        notifier.send_daily_report(products)
    except Exception as e:
        log.error('Daily report failed: %s', e)


def job_weekly_report():
    try:
        log.info('Running weekly ETF summary')
        products = fetch_all_products()
        notifier.send_weekly_report(products)
    except Exception as e:
        log.error('Weekly report failed: %s', e)


def create_scheduler() -> BlockingScheduler:
    scheduler = BlockingScheduler(timezone=MYT_TZ)

    # 8:00am daily — ETF price report
    scheduler.add_job(
        job_daily_report,
        CronTrigger(hour=8, minute=0, timezone=MYT_TZ),
        id='daily_report', replace_existing=True,
    )

    # Sunday 8:00am — weekly summary
    scheduler.add_job(
        job_weekly_report,
        CronTrigger(day_of_week='sun', hour=8, minute=0, timezone=MYT_TZ),
        id='weekly_report', replace_existing=True,
    )

    return scheduler
