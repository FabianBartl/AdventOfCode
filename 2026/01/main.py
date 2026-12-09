
import sys
import collections
from pathlib import Path

def read_input(file: Path) -> list[int]:
  values = []
  with open(file) as fp:
    for line in fp.readlines():
      values.append(int(line.strip()))
  return values


def p1_p2(data: list[int]) -> None:
  histogram = collections.defaultdict(lambda: 0)
  for value in data:
    histogram[value] += 1
  top3 = sorted(histogram.items(), key=lambda i: i[1], reverse=True)[:3]
  print(top3)
  print("result p1:", top3[0][0]*top3[1][0]*top3[2][0])

  top3 = sorted(histogram.items(), key=lambda i: i[1], reverse=False)[:3]
  print(top3)
  print("result p2:", top3[0][0]*top3[1][0]*top3[2][0])


if __name__ == "__main__":
  data = read_input(Path("input1.txt"))
  p1_p2(data)



