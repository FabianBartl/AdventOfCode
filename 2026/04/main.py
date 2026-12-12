
import sys
import math
import itertools
import re
from tqdm import tqdm
from typing import Iterable
from pathlib import Path

from colorama import Fore, Back, Style, init as colorama_init
RESET = Fore.RESET + Back.RESET + Style.RESET_ALL



def read_input(file: Path) -> list[str]:
  with open(file) as fp:
    return [ line.strip() for line in fp.readlines() ]



def show_barcode(barcode: str, repetition: str) -> None:
  rep_len = len(repetition)
  print(f"({rep_len}) ", end="")
  for pos, char in enumerate(barcode):
    if pos < rep_len:
      rep_char = repetition[pos]
      char = Fore.GREEN+char if char == rep_char else Fore.RED+rep_char
      print(char+RESET, end="")
    else:
      break
  print(barcode[pos:])


def repetition_produces_barcode(repetition: str, barcode: str, *, allfixed: bool = False) -> bool:
  factor = math.ceil(len(barcode) / len(repetition))
  reproduced_barcode = (repetition * factor)[:len(barcode)]
  if allfixed:
    return reproduced_barcode == barcode
  return re.match(rf"^{barcode.replace("?", ".")}$", reproduced_barcode) is not None


def trivial_shortest_repetition(barcode: str) -> str:
  repetition = None
  for length in range(1, len(barcode)+1):
    repetition = barcode[:length]
    if repetition_produces_barcode(repetition, barcode, allfixed=True):
      break
  return repetition


def complex_shortest_repetition(barcode: str, with_pbar: bool) -> str:
  if set(barcode) == {"?"}:
    found_repetition = "r"
    return found_repetition
  
  charset = set(barcode)
  charset.discard("?")
  charset = sorted(charset)
  flexible_chars = barcode.count("?")
  products = itertools.product(charset, repeat=flexible_chars)

  pbar_total = len(charset)**flexible_chars
  pbar_desc = barcode if len(barcode) <= (bl:=20) else f"{barcode[:bl]}..."
  pbar = tqdm(products, total=pbar_total, desc=pbar_desc) if with_pbar else products
  
  found_repetition = barcode
  for combi in pbar:
    barcode_variant = barcode
    for char in combi:
      barcode_variant = barcode_variant.replace("?", char, 1)
    repetition_variant = trivial_shortest_repetition(barcode_variant)
    if len(repetition_variant) < len(found_repetition):
      found_repetition = repetition_variant
  
  pbar.close()
  return found_repetition



def p1(data: list[str]) -> None:
  total_instructions = 0
  for barcode in data:
    repetition = complex_shortest_repetition(barcode, False) if "?" in barcode else trivial_shortest_repetition(barcode)
    show_barcode(barcode, repetition)
    total_instructions += len(repetition)

  print("\nresult p1:", total_instructions)


def p2(data: list[str]) -> None:
  barcode = "".join(data)
  # this won't work, it's not efficient ...
  repetition = complex_shortest_repetition(barcode, True)
  show_barcode(barcode, repetition)
  print("\nresult p1:", len(repetition))



if __name__ == "__main__":
  data = read_input(Path(sys.argv[1]))
  # p1(data)
  p2(data)
  print("\n")
