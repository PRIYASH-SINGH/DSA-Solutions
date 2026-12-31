import sys

dirs = ("north", "east", "south", "west")
dd = ((-1, 0), (0, 1), (1, 0), (0, -1))
d_idx = {d: i for i, d in enumerate(dirs)}

def solve():
  lines = [l.strip() for l in sys.stdin if l.strip()]
  if not lines: return

  R, C = map(int, lines[0].split())
  grid = [lines[1+r].split() for r in range(R)]
  names = lines[1+R].split()
  N = len(names)
  nset = set(names)

  mv = {}
  for i, nm in enumerate(names):
      mv[nm] = "".join(lines[2+R+i].split()).upper()

  d0 = {}
  for i in range(N):
    rn, ds = lines[2+R+N+i].split()
    d0[rn] = d_idx[ds.lower()]

  obs = set()
  cp = set()
  bots = {}

  for r in range(R):
     for c in range(C):
        val = grid[r][c]
        if val == "#":
            obs.add((r, c))
        elif val in nset:
          bots[val] = [r, c, d0[val], 0, True, None]
        elif val != ".":
            cp.add((r, c))

  M = len(mv[names[0]])

  for step in range(M):
      act = [nm for nm in names if bots[nm][4]]
      if not act: break

      for nm in act:
        b = bots[nm]
        cmd = mv[nm][step]
        d = b[2]
        if cmd == "L":
            d = (d - 1) % 4
            b[2] = d
        elif cmd == "R":
          d = (d + 1) % 4
          b[2] = d
        dr, dc = dd[d]
        nr, nc = b[0]+dr, b[1]+dc
        if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in obs:
            b[0], b[1] = nr, nc

      got_cp = set()
      for nm in act:
         b = bots[nm]
         p = (b[0], b[1])
         if p in cp:
           b[3] += 10
           b[5] = (b[0], b[1], b[2], b[3])
           got_cp.add(p)
      cp -= got_cp

      st = {nm: bots[nm][3] for nm in act}
      dead = set()
      killers = set()

      cmap = {}
      for nm in act:
        cmap.setdefault((bots[nm][0], bots[nm][1]), []).append(nm)

      for occ in cmap.values():
          if len(occ) >= 2 and len({nm[0] for nm in occ}) > 1:
            mx = max(st[nm] for nm in occ)
            top = [nm for nm in occ if st[nm] == mx]
            tt = {nm[0] for nm in top}
            if len(tt) == 1:
                wt = next(iter(tt))
                for nm in occ:
                  if nm[0] != wt: dead.add(nm)
                for nm in top:
                    killers.add(nm)
            else:
              for nm in occ:
                  dead.add(nm)

      b_act = [nm for nm in act if nm not in dead]
      b_cells = {}
      for nm in b_act:
        b_cells.setdefault((bots[nm][0], bots[nm][1]), []).append(nm)

      ldead = set()
      for sh in b_act:
          sr, sc, sd = bots[sh][0], bots[sh][1], bots[sh][2]
          dr, dc = dd[sd]
          opp = (sd + 2) % 4
          r, c = sr+dr, sc+dc
          while 0 <= r < R and 0 <= c < C and (r, c) not in obs:
            if (r, c) in b_cells:
                for tg in b_cells[(r, c)]:
                  if tg[0] != sh[0]:
                    if bots[tg][2] == opp:
                        if st[sh] > st[tg]:
                          ldead.add(tg); killers.add(sh)
                        elif st[sh] < st[tg]:
                            ldead.add(sh); killers.add(tg)
                        else:
                          ldead.add(sh)
                          ldead.add(tg)
                    else:
                        ldead.add(tg)
                        killers.add(sh)
                break
            r += dr
            c += dc

      dead |= ldead

      for nm in killers:
        if nm not in dead:
            bots[nm][3] += 5

      for nm in dead:
          b = bots[nm]
          if b[5] is not None:
            b[0], b[1], b[2], b[3] = b[5]
          else: b[4] = False

  res = sorted(nm for nm in names if bots[nm][4])
  if not res:
      print(0)
  else:
    for nm in res:
      print(nm, bots[nm][3])

solve()
