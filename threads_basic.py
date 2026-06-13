import threading
import time

from utils.ansi import Ansi
from utils.base import get_perftime, run_simulated_io
from utils.constants import BUSY_WAIT_TIME
from utils.prints import Print


def custom_hook(exc: threading.ExceptHookArgs) -> None:
   Print.error(repr(exc.exc_value), tag=" Custom hook")  # Aqui vem o tratamento do erro


# Último recurso - use somente se o erro persistir após os outros métodos
# Sempre tente 1) arrumar direto no target ou 2) tratar em um método run
# customizado (herança)
# threading.excepthook = custom_hook

if __name__ == "__main__":
   start_time = time.perf_counter()

   # target = função a ser executada
   # args = argumentos da função
   # deamon = se verdadeiro, termina a thread assim que o programa acabar
   t1 = threading.Thread(
      target=run_simulated_io, name="thread1", args=("Work 1", 1, Ansi.pin)
   )

   t2 = threading.Thread(
      target=run_simulated_io, name="thread2", args=("Work 2", 1, Ansi.yel)
   )

   t3 = threading.Thread(
      target=run_simulated_io, name="thread3", args=("Work 3", 1, Ansi.gre)
   )

   t4 = threading.Thread

   curr_thread = threading.current_thread().name  # = MainThread
   Print.header(f"{curr_thread}")
   Print.purple(f"O que está rodando na {curr_thread}")

   temp_threads = [t1, t2, t3]
   temp_threads.extend(
      [
         threading.Thread(
            target=run_simulated_io,
            name=f"thread{i}",
            args=(f"Work {i}", 1, Ansi.rand_fg(true_color=True)),
         )
         for i in range(4, 16)
      ]
   )

   # Busy Wait -> CPU vai bater 100% e fazendo nada
   while temp_threads:
      for t in temp_threads:
         if t.ident is None:
            # Print.green(f"Thread {t.name} iniciada...")
            t.start()

         if not t.is_alive():
            # Print.yellow(f"Thread {t.name} finalizada...")
            temp_threads.remove(t)

      # previne busy wait (busy_wait_time = 1 / 100 [100 ciclos por minuto])
      time.sleep(BUSY_WAIT_TIME)

   get_perftime(start_time)

   Print.ln()
