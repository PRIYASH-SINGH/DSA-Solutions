import sys

d13 = (
 (-2, 0),
 (-1, -1), (-1, 0), (-1, 1),
 (0, -2), (0, -1), (0, 0), (0, 1), (0, 2),
 (1, -1), (1, 0), (1, 1),
 (2, 0),
)
g13 = (
  (2,),
  (2, 5), (0, 1, 3, 6), (2, 7),
  (5,), (1, 4, 6, 9), (2, 5, 7, 10), (3, 6, 8, 11), (7,),
  (5, 10), (6, 9, 11, 12), (7, 10),
  (10,),
)
ALL13 = (1 << 13) - 1

def solve():
  inp = sys.stdin.read().split()
  if not inp: return
  R, C = int(inp[0]), int(inp[1])
  grid = inp[2:2+R]
  N = R*C

  s = -1
  t = -1
  stone = bytearray(N)
  walk = bytearray(N)

  for r in range(R):
      row = grid[r]
      b = r * C
      for c in range(C):
        ch = row[c]
        idx = b+c
        if ch == '#':
            stone[idx] = 1
        elif ch != '.':
          walk[idx] = 1
          if ch == 'S': s = idx
          elif ch == 'D':
              t = idx

  cid = 0
  cmp = [0]*N
  for i in range(N):
    if walk[i] and cmp[i] == 0:
       cid += 1
       cmp[i] = cid
       stk = [i]
       while stk:
         u = stk.pop()
         r, c = divmod(u, C)
         if r > 0 and walk[u-C] and cmp[u-C] == 0:
             cmp[u-C] = cid; stk.append(u-C)
         if r+1 < R and walk[u+C] and cmp[u+C] == 0:
           cmp[u+C] = cid; stk.append(u+C)
         if c > 0 and walk[u-1] and cmp[u-1] == 0:
             cmp[u-1] = cid; stk.append(u-1)
         if c+1 < C and walk[u+1] and cmp[u+1] == 0:
           cmp[u+1] = cid; stk.append(u+1)

  if cmp[s] == cmp[t]:
      print(0)
      return

  tc_map = [() for _ in range(N)]
  sn = bytearray(N)
  for r in range(R):
    b = r*C
    for c in range(C):
       idx = b + c
       if stone[idx]: continue
       f = 0
       cs = []
       if cmp[idx]: cs.append(cmp[idx])
       if r > 0:
           nb = idx - C
           if stone[nb]: f = 1
           elif cmp[nb] and cmp[nb] not in cs: cs.append(cmp[nb])
       if r + 1 < R:
         nb = idx + C
         if stone[nb]: f = 1
         elif cmp[nb] and cmp[nb] not in cs:
             cs.append(cmp[nb])
       if c > 0:
           nb = idx - 1
           if stone[nb]: f = 1
           elif cmp[nb] and cmp[nb] not in cs: cs.append(cmp[nb])
       if c + 1 < C:
         nb = idx + 1
         if stone[nb]: f = 1
         elif cmp[nb] and cmp[nb] not in cs:
             cs.append(cmp[nb])
       sn[idx] = f
       if cs:
           tc_map[idx] = tuple(cs)

  in_q = bytearray(N)
  vis = bytearray(N)
  umsk = [0] * N

  sc = cmp[s]
  cur = [i for i in range(N) if cmp[i] == sc]
  for i in cur: vis[i] = 1

  ans = 0
  while cur:
      q = []
      for v in cur:
        if not in_q[v]:
            in_q[v] = 1
            q.append(v)
        r, c = v // C, v % C
        if r > 0 and not stone[v-C] and not in_q[v-C]:
          in_q[v-C] = 1; q.append(v-C)
        if r+1 < R and not stone[v+C] and not in_q[v+C]:
            in_q[v+C] = 1; q.append(v+C)
        if c > 0 and not stone[v-1] and not in_q[v-1]:
          in_q[v-1] = 1; q.append(v-1)
        if c+1 < C and not stone[v+1] and not in_q[v+1]:
            in_q[v+1] = 1; q.append(v+1)

      nxt = []
      for w in q:
          wr, wc = divmod(w, C)
          for i in range(13):
            dr, dc = d13[i]
            ur, uc = wr + dr, wc + dc
            if 0 <= ur < R and 0 <= uc < C:
               u = ur*C + uc
               if stone[u]: continue
               sk = 12 - i
               m = umsk[u]
               if m & (1 << sk):
                   continue

               if not sn[u]:
                 umsk[u] = ALL13
                 for dr2, dc2 in d13:
                     vr, vc = ur + dr2, uc + dc2
                     if 0 <= vr < R and 0 <= vc < C:
                       v = vr * C + vc
                       if not stone[v] and not vis[v]:
                           vis[v] = 1
                           nxt.append(v)
               else:
                   m |= (1 << sk)
                   stk = [sk]
                   seen = set()
                   while stk:
                     k = stk.pop()
                     dr2, dc2 = d13[k]
                     v = (ur + dr2)*C + (uc + dc2)
                     if not vis[v]:
                         vis[v] = 1
                         nxt.append(v)
                     for nk in g13[k]:
                       if not (m & (1 << nk)):
                         ndr, ndc = d13[nk]
                         nr, nc = ur + ndr, uc + ndc
                         if 0 <= nr < R and 0 <= nc < C and not stone[nr*C + nc]:
                             m |= (1 << nk)
                             stk.append(nk)
                     if tc_map[v]:
                         for x in tc_map[v]:
                           if x not in seen:
                             seen.add(x)
                             for nk in range(13):
                               if not (m & (1 << nk)):
                                   ndr, ndc = d13[nk]
                                   nr, nc = ur + ndr, uc + ndc
                                   if 0 <= nr < R and 0 <= nc < C:
                                     nv = nr*C + nc
                                     if not stone[nv] and x in tc_map[nv]:
                                         m |= (1 << nk)
                                         stk.append(nk)
                   umsk[u] = m

      if not nxt: break

      ans += 1
      i = 0
      while i < len(nxt):
          v = nxt[i]
          i += 1
          if v == t:
            print(ans)
            return
          r, c = divmod(v, C)
          if r > 0 and walk[v-C] and not vis[v-C]:
              vis[v-C] = 1; nxt.append(v-C)
          if r+1 < R and walk[v+C] and not vis[v+C]:
            vis[v+C] = 1; nxt.append(v+C)
          if c > 0 and walk[v-1] and not vis[v-1]:
              vis[v-1] = 1; nxt.append(v-1)
          if c+1 < C and walk[v+1] and not vis[v+1]:
            vis[v+1] = 1; nxt.append(v+1)

      cur = nxt

  print(-1)

solve()