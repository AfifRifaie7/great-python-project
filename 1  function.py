from datetime import datetime
import time

def show_time():
    now: datetime = datetime.now()                          # I put () here is beccause datetime.now() is a method and not attribute/property
    print(f'Time: {now:%H:%M:%S}')

show_time()
time.sleep(4)
show_time()