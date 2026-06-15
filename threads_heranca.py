# Criando Threads por Herança
#
# Recomendações da Documentação:
# - Não é aconselhável sobrescrever outos métodos além de __init__ e run();
# - O __init__ deve ser chamado com argumentos nomeados;
# - O método start deve ser chamado apenas uma vez para preparar tudo antes do run;
# - "ident" da thread é None se ela ainda não foi iniciada;
# - O método is_alive retorna True um pouco antes e depois do método run.
import threading
from collections.abc import Callable
from typing import Any, Callable, Iterable, Mapping

from utils.ansi import Ansi
from utils.base import run_simulated_io
from utils.prints import Print


class MyThread(threading.Thread):
   def __init__(
      self,
      target: Callable[..., object] | None = None,
      name: str | None = None,
      args: Iterable[Any] = (),
   ) -> None:
      super().__init__(
         group=None, target=target, name=name, args=args, kwargs=None, daemon=None
      )


if __name__ == "__main__":
   t1 = MyThread(target=run_simulated_io, args=("Thread 1", 1, "\x1b[38;5;2m]"))
   t1.start()

   Print.clr("Essa é a MainThread", clr=Ansi.cya)
