import time

from utils.ansi import Ansi
from utils.base import get_perftime, run_simulated_io

if __name__ == "__main__":
   start_time = time.perf_counter()

   run_simulated_io("Work 1", 1, Ansi.pin)  # 1 second each
   run_simulated_io("Work 2", 1, Ansi.yel)
   run_simulated_io("Work 3", 1, Ansi.gre)

   get_perftime(start_time)  # About 3 seconds
