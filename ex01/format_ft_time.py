import time
import locale
from datetime import datetime

locale.setlocale(locale.LC_ALL, '')
time_now = time.time()
date_time = datetime.fromtimestamp(time_now)

date_unix = \
locale.format_string("%.4f", time_now, grouping=True)

date_today = date_time.strftime("%b %-d %Y")

print(f"Seconds since January 1, 1970: \
{date_unix} or {time_now:.2e} in scientific notation")
print(date_today)