
import sys
import os
import numpy as np
from typing import Iterable
from pathlib import Path

from colorama import Fore, Back, Style, init as colorama_init
RESET = Fore.RESET + Back.RESET + Style.RESET_ALL



def read_input(file: Path) -> list[np.ndarray]:
  data = []
  with open(file) as fp:
    for rownum, line in enumerate(fp.readlines()):
      line = line.strip()
      if line != "" and rownum == 0:
        data.append([])
      elif line == "":
        if data:
          data[-1] = np.array(data[-1])
        data.append([])
        continue
      data[-1].append(list(line))
  return data


def point_in_square(point: tuple[int, int], tl: tuple[int, int], size: int) -> bool:
  x, y = point
  tlx, tly = tl
  return tlx <= x <= tlx+size and tly <= y <= tly+size



def show_field(field: np.ndarray, *, corners: Iterable[tuple[int,int]] = None, tl: tuple[int, int] = None, size: int = None) -> None:
  out = []
  for rownum, row in enumerate(field):
    for colnum, col in enumerate(row):
      highlight = ""
      if corners and (rownum, colnum) in corners \
      or tl and size and point_in_square((rownum, colnum), tl, size):
        highlight = Back.WHITE
      cell = field[rownum][colnum]
      style = Back.BLACK
      cell = "🌲" if cell == "#" else "  "
      out.extend([style, highlight, cell, RESET])
    out.append("\n")
  print("".join(out), flush=True)



def p1(field: np.ndarray, show: bool = True) -> None:
  field_size = (len(field), len(field[0]))
  square_sizes = range(1, min(field_size)+1)
  four_trees = ["#", "#", "#", "#"]
  total_squares = 0
  
  for size in square_sizes:
    for rownum, row in enumerate(field):
      for colnum, cell in enumerate(row):
        if rownum+size >= len(field) or colnum+size >= len(row):
          continue

        corners = [(rownum, colnum), (rownum, colnum+size), (rownum+size, colnum), (rownum+size, colnum+size)]
        corner_cells = [ field[c[0]][c[1]] for c in corners ]
        if corner_cells == four_trees:
          total_squares += 1
          if show:
            #os.system("clear")
            print(f"\n{size=}")
            show_field(field, tl=(rownum, colnum), size=size)

  print("result p1:", total_squares)



def get_corners(tl: tuple[int,int], size: int, rot: int) -> Iterable[tuple[int,int]]:
  x, y = tl
  tl = (x         , y     +rot)
  tr = (x     +rot, y+size    )
  bl = (x+size-rot, y         )
  br = (x+size    , y+size-rot)
  return tl, tr, bl, br



def p2(field: np.ndarray, show: bool = True) -> None:
  field_size = (len(field), len(field[0]))
  square_sizes = range(1, min(field_size)+1)
  four_trees = ["#", "#", "#", "#"]
  total_squares = 0
  
  for size in square_sizes:
    for rotation in range(0, size):
      for rownum, row in enumerate(field):
        for colnum, cell in enumerate(row):
          if rownum+size >= len(field) or colnum+size >= len(row):
            continue

          tl = (rownum, colnum)
          corners = get_corners(tl, size, rotation)
          corner_cells = [ field[c[0]][c[1]] for c in corners ]
          if corner_cells == four_trees:
            total_squares += 1
            if show:
              #os.system("clear")
              print(f"\n{size=}")
              if rotation == 0:
                show_field(field, tl=tl, size=size)
              else:
                show_field(field, corners=corners)

  print("result p1:", total_squares)



if __name__ == "__main__":
  data = read_input(Path(sys.argv[1]))
  for field in data:
    p1(field)
    # p2(field)
    print("\n")
