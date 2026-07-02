import sys
if sys.version_info >= (3, 14):
    sys.path.insert(1, '/home/penyahpepijat/py314-packages')
import logging

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('investment_agent.log'),
    ],
)

log = logging.getLogger(__name__)

from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from telegram_utils import send_message
from scheduler import create_scheduler
import notifier


def verify_telegram() -> bool:
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        log.warning('Telegram not configured — check .env')
        return False
    ok = send_message('🔌 ETF Tracker: Telegram connection verified')
    if ok:
        log.info('Telegram verified')
    else:
        log.warning('Telegram ping failed')
    return ok


def main():
    log.info('ETF Market Tracker starting')
    verify_telegram()
    notifier.send_startup()

    scheduler = create_scheduler()
    log.info('Scheduler ready. Jobs: %s', [job.id for job in scheduler.get_jobs()])

    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        send_message('🛑 ETF Tracker stopped.')
        log.info('Tracker stopped')


if __name__ == '__main__':
    main()
