# app/worker.py
import time
import logging
import threading
import schedule
from queue import Queue
from ratelimiter import RateLimiter
from app.messaging import send_whatsapp_message

logger = logging.getLogger(__name__)

# Message queue and rate limiting
message_queue = Queue()
# Rate limit: 10,000 messages per day = ~7 messages per minute
rate_limiter = RateLimiter(max_calls=7, period=60)

# Counter for daily message quota
message_counter = 0
MAX_DAILY_MESSAGES = 10000

def message_worker():
    """Process messages from queue with rate limiting"""
    global message_counter
    
    while True:
        if message_counter >= MAX_DAILY_MESSAGES:
            logger.warning("Daily message limit reached. Waiting for reset.")
            time.sleep(60)  # Check again in a minute
            continue
            
        # Get message from queue
        if not message_queue.empty():
            with rate_limiter:
                message_data = message_queue.get()
                result = send_whatsapp_message(
                    message_data["to_number"], 
                    message_data["message"]
                )
                
                if result:
                    message_counter += 1
                    logger.info(f"Daily message count: {message_counter}/{MAX_DAILY_MESSAGES}")
                
                message_queue.task_done()
        else:
            # If queue is empty, sleep briefly
            time.sleep(0.1)

def reset_daily_counter():
    """Reset the daily message counter"""
    global message_counter
    message_counter = 0
    logger.info("Daily message counter reset to 0")

def start_worker_thread():
    """Start the worker thread for processing messages"""
    worker_thread = threading.Thread(target=message_worker, daemon=True)
    worker_thread.start()
    return worker_thread

def start_scheduler_thread():
    """Start scheduler thread for daily counter reset"""
    # Schedule daily counter reset (midnight)
    schedule.every().day.at("00:00").do(reset_daily_counter)
    
    def run_scheduler():
        while True:
            schedule.run_pending()
            time.sleep(60)
    
    scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
    scheduler_thread.start()
    return scheduler_thread