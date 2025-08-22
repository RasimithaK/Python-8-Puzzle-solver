from collections import deque
def solve(start,goal):
    moves={0:[1,3],1:[0,2,4],2:[1,5],3:[0,4,6],4:[1,3,5,7],5:[2,4,8],6:[3,7],7:[4,6,8],8:[5,7]}
    q,vis=deque([(start,start.index(0),0)]),{tuple(start)}
    while q:
        state,z,d=q.popleft()
        if state==goal:return d
        for m in moves[z]:
            ns=list(state);ns[z],ns[m]=ns[m],ns[z]
            t=tuple(ns)
            if t not in vis:vis.add(t);q.append((ns,m,d+1))
print("Moves:",solve([3,1,2,4,7,5,6,8,0],[0,1,2,3,4,5,6,7,8]))
