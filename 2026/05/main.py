
import sys
import math
import itertools
import re
from tqdm import tqdm
from typing import Iterable, Callable
from pathlib import Path



def read_input(file: Path) -> set[str]:
  with open(file) as fp:
    return set(fp.readline().strip().split(" "))



RE_APPEND = re.compile(r"\[(\d+)\]")
RE_MULTIPLY = re.compile(r"\[\*(\d+)\]")
RE_DIVIDE = re.compile(r"\[/(\d+)\]")
RE_REPLACE = re.compile(r"\[(\d+)->(\d+)\]")
RE_OCTAL = re.compile(r"\[oct\]")
RE_REMOVE = re.compile(r"\[bksp\]")

def parse_instruction(instruction: str) -> Callable[[int], tuple[str, int]]:
  if (matched := re.match(RE_APPEND, instruction)):
    num = int(matched.group(1))
    return lambda current: (matched.group(0), num if current == 0 else current*10 + num)

  if (matched := re.match(RE_MULTIPLY, instruction)):
    num = int(matched.group(1))
    return lambda current: (matched.group(0), current * num)

  if (matched := re.match(RE_DIVIDE, instruction)):
    num = int(matched.group(1))
    return lambda current: (matched.group(0), math.floor(current / num))

  if (matched := re.match(RE_REPLACE, instruction)):
    old = matched.group(1)
    new = matched.group(2)
    return lambda current: (matched.group(0), int(str(current).replace(old, new)))

  if (matched := re.match(RE_OCTAL, instruction)):
    return lambda current: (matched.group(0), int(oct(current)[2:]))

  if (matched := re.match(RE_REMOVE, instruction)):
    return lambda current: (matched.group(0), current // 10)

  raise ValueError(f"invalid instruction: {instruction!r}")



def exec_instructions(instructions: list[Callable[[int], tuple[str, int]]], start: int, cap: int = False) -> tuple[list[str|int], int]:
  current = start
  history = [start]
  for instruction in instructions:
    name, new = instruction(current)
    if isinstance(cap, int) and new > cap:
      continue
    history.extend((name, new))
    current = new
  return history, current



def p1(data: set[str]) -> None:
  start = 0
  reachable = set()
  instructions = [ parse_instruction(instruction) for instruction in data ]
  histories = []
  
  for length in range(3):
    for combi in itertools.product(instructions, repeat=length+1):
      history, result = exec_instructions(combi, start, False)
      if result not in reachable:
        reachable.add(result)
        histories.append(history)
  
  for history in sorted(histories, key=lambda h: h[-1]):
    result = history[-1]
    if result != 0:
      print(f"{result:>4}: {" ".join(filter(lambda h: isinstance(h, str), history))}")
    
  print("\nresult p1:", sum(reachable))



def p2(data: set[str]) -> None:
  start = 0
  cap = 9999  # 4 digits
  reachable: set[int] = set()
  instructions = [ parse_instruction(instruction) for instruction in data ]
  histories = []
  
  # todo: find efficient solution
  for length in range(100):
    for combi in itertools.product(instructions, repeat=length+1):
      history, result = exec_instructions(combi, start, cap)
      if result not in reachable:
        reachable.add(result)
        histories.append(history)
  
  for history in sorted(histories, key=lambda h: h[-1]):
    result = history[-1]
    if result != 0:
      print(f"{result:>4}: {" ".join(filter(lambda h: isinstance(h, str), history))}")
    
  print("\nresult p2:", sum(reachable))



if __name__ == "__main__":
  data = read_input(Path(sys.argv[1]))
  # p1(data)
  p2(data)
