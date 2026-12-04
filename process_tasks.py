import random
import time
from datetime import datetime


def process_task(results):
    wait_time = random.uniform(0, 1)
    time.sleep(wait_time)

    current_time = datetime.now().strftime("%H:%M:%S.%f")
    results.put(current_time)