
import itertools
import sys
import math
from typing import Iterable
from pathlib import Path

def read_input(file: Path) -> list[str]:
  with open(file) as fp:
    return [ line.strip() for line in fp.readlines() ]


def show_state(prefix: str, pattern: str, pos: int, suffix: str = "") -> None:
  factor = math.ceil(pos / len(pattern) + 1)
  print(f"{prefix}{pattern*factor}")
  print(f"{' '*len(prefix)}{' '*(pos-1)}^ {suffix}")



def p1_v2(program: str, pattern: str) -> None:
  cycle = itertools.cycle(pattern)
  print("program:", program)
  show_state("-: ", pattern, 0)

  pos = 0
  old_pos = 0

  next(cycle)
  while program:
    color = next(cycle)
    old_pos = pos
    pos += 1
    if color == program[0]:
      show_state(f"{program[0]}: ", pattern, pos+1, pos-old_pos)
      program = program[1:]
  print("result p1:", pos)


def p1_v1(program: str, pattern: str) -> None:
  cycle = itertools.cycle(pattern)
  print("program:", program)
  show_state("-: ", pattern, 0)
  
  pos = 0
  old_pos = 0
  color = None

  next(cycle)
  for waypoint in program:
    old_pos = pos
    while True:
      color = next(cycle)
      pos += 1
      if color == waypoint:
        break
    show_state(f"{waypoint}: ", pattern, pos+1, pos-old_pos)
  print("result p1:", pos)



# something is broken here
def p2(program: list[str], pattern: list[str]) -> None:
  cycle = itertools.cycle(range(len(pattern)))
  print("program:", "".join(program))
  show_state("-: ", "".join(pattern), 0)

  pos = 0
  actual_program = []
  
  next(cycle)
  while program:
    color_ind = next(cycle)
    partial_pattern = (pattern[color_ind:] + pattern[:color_ind]) * 2

    best_wp_dist = (program[0], 0)
    for waypoint in set(program):
      possible_dist = partial_pattern.index(waypoint)
      if possible_dist > best_wp_dist[1]:
        best_wp_dist = (waypoint, possible_dist)
    
    pos += best_wp_dist[1]
    program.remove(best_wp_dist[0])
    actual_program.append(best_wp_dist[0])

    show_state(f"{best_wp_dist[0]}: ", "".join(pattern), pos, best_wp_dist[1])

  print("actual program:", "".join(actual_program))
  print("result p2:", pos)



if __name__ == "__main__":
  pattern = "roygbv"
  data = read_input(Path(sys.argv[1]))
  for row in data:
    # p1_v1(row, pattern)
    # p1_v2(row, pattern)
    p2(list(row), list(pattern))
    print("\n")
