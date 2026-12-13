
import sys
import math
import numpy as np
import collections
from typing import Optional
from pathlib import Path



def read_input(file: Path) -> dict[int, set[int]]:
  connections: dict[int, set[int]] = collections.defaultdict(set)
  with open(file) as fp:
    for line in fp.readlines():
      line = line.strip()
      left, right = line.split("-")

      nodeA = int(left)
      for nodeB in map(int, right.split(",")):
        connections[nodeA].add(nodeB)
        connections[nodeB].add(nodeA)

  return dict(connections)



def show_grid(grid: np.ndarray, empty: int = -1) -> None:
  out = []
  max_len = len(str(np.max(grid)))
  for row in grid:
    for cell in row:
      if cell == empty:
        cell = "."
      out.append(f" {cell:^{max_len}} ")
    out.append("\n")
  print("".join(out), flush=True)


def next_empty_field(grid: np.ndarray, rc: tuple[int, int], *, border: bool = False, empty: int = -1) -> Optional[tuple[int, int]]:
  rmax, cmax = grid.shape
  r, c = rc
  fields = [(r-1,c), (r,c+1), (r+1, c), (r, c-1)]
  for fr, fc in fields:
    if 0 <= fr < rmax and 0 <= fc <= cmax:
      if not border or border and (fr in {0, rmax-1} or fc in {0, cmax-1}):
        if grid[fr,fc] == empty:
          return (fr, fc)
  return None



def create_grid(connections: dict[int, set[int]]) -> np.ndarray:
  size = int(math.sqrt(len(connections)))
  grid = np.zeros((size, size), dtype=int)
  grid[grid == 0] = -1

  corners: set[int] = { conn[0] for conn in connections.items() if len(conn[1]) == 2 }
  edges: set[int] = { conn[0] for conn in connections.items() if len(conn[1]) == 3 }


  start = list(corners)[0]
  r, c = 0, 0
  grid[r,c] = start
  visited = {start}
  break_while = False
  
  while True:
    current = grid[r,c]
    visited.add(current)
    if break_while:
      break

    for neighbor in connections[current]:
      if neighbor in visited:
        continue
      
      prefer_border = neighbor in edges or neighbor in corners
      field = next_empty_field(grid, (r,c), border=prefer_border)
      grid[field] = neighbor

    r,c = field

    show_grid(grid)
    input("enter...")
    
  return grid



def p1(connections: dict[int, set[int]]) -> None:
  grid = create_grid(connections)
  size = len(grid)
  center = grid[size//2, size//2]
  print("\nresult p1:", center)



if __name__ == "__main__":
  data = read_input(Path(sys.argv[1]))
  p1(data)
  # p2(data)
