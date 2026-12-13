file = "./example1.txt"
# file = "./input1.txt"

with open(file) as f:
    pass

#!/usr/bin/env python3

import sys
from collections import defaultdict, deque
from collections.abc import Mapping
from itertools import combinations
from queue import PriorityQueue
from typing import NotRequired, TypedDict

Pos = tuple[int, int]
Map = Mapping[Pos, str]
Distances = Mapping[Pos, dict[Pos, int]]
Edges = Mapping[str, set[Pos]]

DIRS = [(-1, 0), (0, -1), (1, 0), (0, 1)]

class Room(TypedDict):
  mundane: NotRequired[Map]
  recursive: NotRequired[Map]
  bounds: NotRequired[Pos]
  rbounds: NotRequired[Pos]

def distance(rooms: Map, start: Pos, end: Pos) -> int:
  q = deque([(start, 0)])
  seen = {start}

  while q:
    (x, y), steps = q.popleft()
    if (x, y) == end:
      return steps

    for nx, ny in ((x + dx, y + dy) for dx, dy in DIRS):
      if (nx, ny) in seen or (nx, ny) not in rooms or rooms[(nx, ny)] != ".":
        continue
      seen.add((nx, ny))
      q.append(((nx, ny), steps + 1))

  return -1

def rdistance(
    rooms: Map,
    paths: Mapping[str, Distances],
    edges: Mapping[str, Edges],
    rstart: Pos,
    mstart: Pos,
    rend: Pos,
    mend: Pos) -> int:

  q: PriorityQueue[tuple[int, Pos, Pos]] = PriorityQueue()
  q.put((0, rstart, mstart))
  seen = {(rstart, mstart)}

  while not q.empty():
    steps, (rx, ry), (x, y) = q.get()

    if ((rx, ry), (x, y)) == (rend, mend):
      return steps

    room = rooms[rx, ry]
    exits = paths[room][x, y] | {(x, y): 0}

    for exit in exits:
      if ((rx, ry), exit) == (rend, mend):
        return steps + exits[exit]
      seen.add(((rx, ry), exit))

    for dx, dy in DIRS:
      nrx, nry = rx + dx, ry + dy
      if (nrx, nry) not in rooms:
        continue

      nroom = rooms[(nrx, nry)]

      if dx == -1:
        doorways = (
          ((ox, oy), (ix, iy))
          for ox, oy in edges[room]["L"]
          for ix, iy in edges[nroom]["R"]
          if oy == iy and (ox, oy) in exits
        )
      elif dy == -1:
        doorways = (
          ((ox, oy), (ix, iy))
          for ox, oy in edges[room]["T"]
          for ix, iy in edges[nroom]["B"]
          if ox == ix and (ox, oy) in exits
        )
      elif dx == 1:
        doorways = (
          ((ox, oy), (ix, iy))
          for ox, oy in edges[room]["R"]
          for ix, iy in edges[nroom]["L"]
          if oy == iy and (ox, oy) in exits
        )
      else:
        doorways = (
          ((ox, oy), (ix, iy))
          for ox, oy in edges[room]["B"]
          for ix, iy in edges[nroom]["T"]
          if ox == ix and (ox, oy) in exits
        )

      for exit, entrance in doorways:
        if ((nrx, nry), entrance) in seen:
          continue
        seen.add(((nrx, nry), entrance))
        q.put((steps + exits[exit] + 1, (nrx, nry), entrance))

  return -1

def recurse(
    rooms: Mapping[str, Room],
    paths: Mapping[str, Distances],
    edges: Mapping[str, Edges]) -> tuple[Mapping[str, Distances], Mapping[str, Edges]]:

  distance_map = {}
  edge_map = {}

  for room, map in rooms.items():
    distances: Distances = defaultdict(dict)
    mx, my = map["bounds"]
    rmx, rmy = map["rbounds"]

    lefts = [((0, y), pos) for y in range(my) for pos in edges[map["recursive"][0, y]]["L"]]
    tops = [((x, 0), pos) for x in range(mx) for pos in edges[map["recursive"][x, 0]]["T"]]
    rights = [((mx - 1, y), pos) for y in range(my) for pos in edges[map["recursive"][mx - 1, y]]["R"]]
    bottoms = [((x, my - 1), pos) for x in range(mx) for pos in edges[map["recursive"][x, my - 1]]["B"]]

    for ((srpos, spos), (erpos, epos)) in combinations(lefts + tops + rights + bottoms, 2):
      steps = rdistance(map["recursive"], paths, edges, srpos, spos, erpos, epos)
      if steps > 0:
        sx, sy = srpos[0] * rmx + spos[0], srpos[1] * rmy + spos[1]
        ex, ey = erpos[0] * rmx + epos[0], erpos[1] * rmy + epos[1]
        distances[sx, sy][ex, ey] = distances[ex, ey][sx, sy] = steps

    map["rbounds"] = (mx * rmx, my * rmy)
    distance_map[room] = distances
    edge_map[room] = {"L": set(), "T": set(), "R": set(), "B": set()}
    for x, y in distances:
      match (x, y):
        case (0, _): edge_map[room]["L"].add((x, y))
        case (_, 0): edge_map[room]["T"].add((x, y))
        case (px, _) if px == map["rbounds"][0] - 1: edge_map[room]["R"].add((x, y))
        case (_, py) if py == map["rbounds"][1] - 1: edge_map[room]["B"].add((x, y))

  return distance_map, edge_map

def run() -> None:
  rooms: Mapping[str, Room] = {}

  with open('input1.txt') as f:
    regions = [r.strip() for r in f.read().split("\n\n")]
    for region in regions:
      if region.strip().startswith("Room"):
        room_id = region[6]
        rooms[room_id] = {}
      elif region[0] in "#.":
        rooms[room_id]["bounds"] = rooms[room_id]["rbounds"] = (region.index("\n"), region.count("\n") + 1)
        rooms[room_id]["mundane"] = {
          (x, y): c
          for y, line in enumerate(region.split("\n"))
          for x, c in enumerate(line)
        }
      elif len(region):
        rooms[room_id]["recursive"] = {
          (x, y): id
          for y, line in enumerate(region.split("\n"))
          for x, id in enumerate(line)
        }

  distance_map = {}
  edge_map = {}

  for room, map in rooms.items():
    distances: Distances = defaultdict(dict)
    mx, my = map["bounds"]

    left = next((0, y) for y in range(my) if map["mundane"][0, y] == ".")
    top = next((x, 0) for x in range(mx) if map["mundane"][x, 0] == ".")
    right = next((mx - 1, y) for y in range(my) if map["mundane"][mx - 1, y] == ".")
    bottom = next((x, my - 1) for x in range(mx) if map["mundane"][x, my - 1] == ".")

    edge_map[room] = {"L": {left}, "T": {top}, "R": {right}, "B": {bottom}}

    for pos1, pos2 in combinations((left, top, right, bottom), 2):
      steps = distance(map["mundane"], pos1, pos2)
      if steps > 0:
        distances[pos1][pos2] = distances[pos2][pos1] = steps

    distance_map[room] = distances

  for _ in range(9):
    distance_map, edge_map = recurse(rooms, distance_map, edge_map)

  steps = min(
    steps
    for left in edge_map["T"]["L"]
    for edge, steps in distance_map["T"][left].items()
    if edge in edge_map["T"]["R"]
  )

  print(f"Fewest steps required: {steps}")

if __name__ == '__main__':
  run()
  sys.exit(0)

