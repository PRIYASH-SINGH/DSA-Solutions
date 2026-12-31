import sys

def solve():
  inp = [l.strip() for l in sys.stdin if l.strip()]
  if not inp: return

  n = int(inp[0])
  tabs = {1: (["HOME"], 0)}
  cur = 1
  nid = 1
  stk = []

  for l in inp[1:1+n]:
      p = l.split()
      op = p[0]

      if op == "VISIT":
        if cur is not None:
            h, i = tabs[cur]
            del h[i+1:]
            h.append(p[1])
            tabs[cur] = (h, i + 1)

      elif op == "BACK":
          if cur is not None:
            h, i = tabs[cur]
            tabs[cur] = (h, max(0, i - int(p[1])))

      elif op == "FORWARD":
        if cur is not None:
           h, i = tabs[cur]
           tabs[cur] = (h, min(len(h)-1, i + int(p[1])))

      elif op == "NEW":
          nid += 1
          tabs[nid] = ([p[1]], 0)
          cur = nid

      elif op == "SWITCH":
        tid = int(p[1])
        if tid in tabs: cur = tid

      elif op == "CLOSE":
          if cur is not None:
              h, i = tabs.pop(cur)
              stk.append((cur, h, i))
              cur = max(tabs) if tabs else None

      elif op == "RESTORE":
        if stk:
            tid, h, i = stk.pop()
            tabs[tid] = (h, i)
            cur = tid

  if not tabs:
      print("EMPTY")
  else:
    ids = sorted(tabs)
    print(len(ids), cur)
    print(*ids)

solve()
