
import sys
import math
import numpy as np
import collections
import time
from typing import Optional, Any
from pathlib import Path

from colorama import Fore, Back, Style, init as colorama_init
RESET = Fore.RESET + Back.RESET + Style.RESET_ALL



class Node:
  def __init__(self, id: int, rc: tuple[int,int] = None) -> None:
    self.__id = id
    self.__rc = rc
    self.__neighbors: set[Node] = set()
  
  def __repr__(self) -> str:
    return f"{__class__.__name__}(id={self.id!r}, rc={self.rc!r}) with neighbors={set(neighbor.id for neighbor in self.neighbors)}"
  def __str__(self) -> str:
    return self.__repr__()
  def __hash__(self) -> int:
    return hash(self.id)
  def __eq__(self, node: Node|int) -> bool:
    if isinstance(node, Node):
      return node.id == self.id
    if isinstance(node, int):
      return node == self.id
    raise TypeError
  def __ge__(self, node: Node|int) -> bool:
    if isinstance(node, Node):
      return node.id >= self.id
    if isinstance(node, int):
      return node >= self.id
    raise TypeError
  
  @property
  def id(self) -> int:
    return self.__id
  @property
  def rc(self) -> list[Node]:
    return self.__rc
  @rc.setter
  def rc(self, rc: tuple[int,int]) -> None:
    if self.__rc is not None:
      raise ValueError(f"can't overwrite rc={self.rc} of node {self.id}")
    self.__rc = rc
  @property
  def neighbors(self) -> list[Node]:
    return self.__neighbors
    
  def add_neighbor(self, neighbor: Node, *, update_other: bool = True) -> None:
    if len(self.neighbors) == 4:
      raise IndexError(f"a Node can't have more than 4 neighbors")
    self.__neighbors.add(neighbor)
    if update_other:
      neighbor.add_neighbor(self, update_other=False)
  
  def remove_neighbor(self, neighbor: Node, *, update_other: bool = True) -> None:
    if neighbor not in self.neighbors:
      raise ValueError(f"node {neighbor.id} is not a neighbor of {self.id} and therefore can't be removed")
    self.neighbors.remove(neighbor)
    if update_other:
      neighbor.remove_neighbor(self, update_other=False)


SLEEP = 0
EMPTY = Node(-1)


def read_input(file: Path) -> dict[int, set[int]]:
  adjacency_mtx: dict[int, set[int]] = collections.defaultdict(set)
  with open(file) as fp:
    for line in fp.readlines():
      line = line.strip()
      left, right = line.split("-")

      nodeA = int(left)
      for nodeB in map(int, right.split(",")):
        adjacency_mtx[nodeA].add(nodeB)
        adjacency_mtx[nodeB].add(nodeA)

  return dict(adjacency_mtx)



def show_grid(grid: np.ndarray, *, prefix: str = "", colors: dict[tuple[int,int], str] = {}) -> None:
  out = [f"{prefix}\n"]
  max_id_len = max( len(str(cell.id)) for row in grid for cell in row )
  for r, row in enumerate(grid):
    for c, cell in enumerate(row):
      cell = cell.id if cell != EMPTY else "."
      color = colors.get((r,c), "")
      out.append(f" {color}{cell:^{max_id_len}}{RESET} ")
    out.append("\n")
  print("".join(out), flush=True)
  if SLEEP > 0:
    time.sleep(SLEEP)



def next_empty_border_field(grid: np.ndarray, rc: tuple[int, int]) -> Optional[tuple[int, int]]:
  rmax, cmax = grid.shape
  r, c = rc
  fields = [(r-1,c), (r,c+1), (r+1, c), (r, c-1)]
  for fr, fc in fields:
    inside_border = 0 <= fr < rmax and 0 <= fc < cmax
    on_border_line = fr in {0, rmax-1} or fc in {0, cmax-1}
    if inside_border and on_border_line:
      if grid[fr,fc] == EMPTY:
        return (fr, fc)
  return None



def explore_border(adjacency_mtx: dict[int, set[int]]) -> tuple[np.ndarray, Node]:
  size = int(math.sqrt(len(adjacency_mtx)))
  grid = np.zeros((size, size), dtype=object)
  grid[grid == 0] = EMPTY
  
  corners = { node_id for node_id, neighbor_ids in adjacency_mtx.items() if len(neighbor_ids) == 2 }
  edges = { node_id for node_id, neighbor_ids in adjacency_mtx.items() if len(neighbor_ids) == 3 }
  border = corners | edges
  
  root_node = Node(list(corners)[0], (0,0))
  grid[root_node.rc] = root_node
  visited: set[int] = {root_node}
  current_node = root_node
  
  print("root node:", root_node)
  print("corners:", corners)
  print("edges:", edges, end="\n\n")
  
  prefix = lambda node: f"neighbors of current node {node.id} at {node.rc}:  {";  ".join(map(str, node.neighbors))}"

  while not border <= visited:
    show_grid(grid, prefix=prefix(current_node))

    for neighbor_id in adjacency_mtx[current_node.id]:
      if neighbor_id in border and neighbor_id not in visited:

        neighbor_node = Node(neighbor_id, rc=next_empty_border_field(grid, current_node.rc))
        current_node.add_neighbor(neighbor_node)
        visited.add(neighbor_node.id)
        grid[neighbor_node.rc] = neighbor_node

        current_node = neighbor_node
        break

  current_node.add_neighbor(root_node)
  show_grid(grid, prefix=prefix(current_node))

  return grid, root_node



def get_nth_border_node(root_node: Node, nth: int) -> Node:
  visited: set[int] = {root_node}
  current_node = root_node
  
  while nth > 0:
    unvisited_neighbors_on_border = [ nb for nb in current_node.neighbors if len(nb.neighbors) != 4 and nb.id not in visited ]
    next_node = sorted(unvisited_neighbors_on_border, key=lambda node: node.id)[0]
    visited.add(next_node)

    current_node = next_node
    nth -= 1

  return current_node



def search_node(id: int) -> Node:
  pass



def insert_straight_vertical_path(grid: np.ndarray, path: list[Node]) -> None:
  first_node = path[0]
  last_node = path[-1]

  rmax, cmax = grid.shape
  if first_node.rc[0] != 0 or last_node.rc[0] != rmax-1:
    raise IndexError(f"first node {first_node.id} is not on top or last node {last_node.id} is not on bottom border")
  if first_node.rc[1] != last_node.rc[1]:
    raise IndexError(f"column of first node {first_node.id} at {first_node.rc} is not equal with column of last node {last_node.id} at {last_node.rc}")
  
  r,c = first_node.rc
  for node in path:
    if node.rc is None:
      grid[r,c] = node
      node.rc = r,c
    r += 1
    show_grid(grid)
  
  return



# https://de.wikipedia.org/wiki/Dijkstra-Algorithmus#Algorithmus_in_Pseudocode
def compute_shortest_path(adjacency_mtx: dict[int, set[int]], start_id: int, target_id: int) -> list[int]:
  
  distances: dict[int, float] = { node_id: float("inf") for node_id in adjacency_mtx.keys() }
  predecessor: dict[int, int|None] = { node_id: None for node_id in adjacency_mtx.keys() }
  distances[start_id] = 0
  queue: set[int] = set(adjacency_mtx.keys())
  
  while queue:
    current_node_id = min(queue, key=lambda node_id: distances[node_id])
    queue.discard(current_node_id)
    
    if current_node_id == target_id:
      break
    
    for neighbor_id in adjacency_mtx[current_node_id]:
      if neighbor_id not in queue:
        continue

      new_dist = distances[current_node_id] + 1
      if new_dist < distances[neighbor_id]:
        distances[neighbor_id] = new_dist
        predecessor[neighbor_id] = current_node_id
  
  path: list[int] = [target_id]
  current_node_id = target_id
  while (current_node_id := predecessor[current_node_id]) is not None:
    path.insert(0, current_node_id)
  
  return path



def p1(adjacency_mtx: dict[int, set[int]]) -> None:
  size = int(math.sqrt(len(adjacency_mtx)))
  grid, root_node = explore_border(adjacency_mtx)
  
  start_node = get_nth_border_node(root_node, int(size*0.5))
  target_node = get_nth_border_node(root_node, int(size*2.5)-2)
  prefix = f"find shortest path from node {Fore.MAGENTA}{start_node.id}{RESET} to node {Fore.CYAN}{target_node.id}{RESET}"
  show_grid(grid, prefix=prefix, colors={start_node.rc: Fore.MAGENTA, target_node.rc: Fore.CYAN})
  
  shortest_path = compute_shortest_path(adjacency_mtx, start_node.id, target_node.id)
  shortest_path_nodes = [start_node] + [ Node(node_id) for node_id in shortest_path[1:-1] ] + [target_node]
  center_node = shortest_path_nodes[len(shortest_path)//2]
  
  insert_straight_vertical_path(grid, shortest_path_nodes)
  prefix = f"found center node {Fore.GREEN}{center_node.id}{RESET}"
  show_grid(grid, prefix=prefix, colors={center_node.rc: Fore.GREEN})

  print("\nresult p1:", center_node.id)



if __name__ == "__main__":
  data = read_input(Path(sys.argv[1]))
  p1(data)
  # p2(data)
