import os
from dotenv import load_dotenv

load_dotenv()

# Top 3 Malaysian tracker/index ETFs (public market data — no personal advice)
TRACKED_PRODUCTS = {
    'KLCI ETF': {
        'code': '0827.KL',
        'description': 'Tracks FBM KLCI (Top 30 Bursa Malaysia)',
    },
    'MyETF Dow Jones': {
        'code': '0828.KL',
        'description': 'Tracks Dow Jones Islamic Market Malaysia',
    },
    'CIMB FTSE Asean 40': {
        'code': '0822.KL',
        'description': 'Tracks FTSE/ASEAN 40 Index',
    },
}

MARKET_OPEN  = '09:00'
MARKET_CLOSE = '17:00'
TIMEZONE     = 'Asia/Kuala_Lumpur'

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
TELEGRAM_CHAT_ID   = os.getenv('TELEGRAM_CHAT_ID', '')
