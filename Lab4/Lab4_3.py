import logging
from random import randint

nums = [randint(-100, 100) for _ in range(10)]

logging.basicConfig(level = logging.INFO, format="%(asctime)s %(message)s", datefmt="%H:%M:%S")

for x in nums:
    try:
        result = 42 / x
        if 42 % x == 0:
            logging.info(f"|| 42 делится на {x} без остатка с результатом: {result}")
        elif 42 % x != 0:
            logging.warning(f"|| 42 делится на {x} с остатком с результатом: {result}")
    except ZeroDivisionError:
        logging.error(f"|| Среди деителей встретился ноль")