def run_disk_scheduling(requests, head, disk_size=200, direction="right"):
    q=list(map(int,requests)); head=int(head); disk_size=int(disk_size)
    if disk_size<=0 or not 0<=head<disk_size: raise ValueError("Head must be within disk bounds.")
    if any(not 0<=x<disk_size for x in q): raise ValueError("Every request must be within disk bounds.")
    if direction not in ("left","right"): raise ValueError("Direction must be left or right.")
    def measure(seq):
        path=[head]+seq
        return {"sequence":seq,"total_movement":sum(abs(path[i]-path[i-1]) for i in range(1,len(path)))}
    # FCFS
    fcfs=q[:]
    # SSTF
    pending=q[:]; cur=head; sstf=[]
    while pending:
        nxt=min(pending,key=lambda x:abs(x-cur)); sstf.append(nxt); pending.remove(nxt); cur=nxt
    # SCAN: visit one disk edge, then reverse.
    left=sorted([x for x in q if x<head]); right=sorted([x for x in q if x>=head])
    if direction=="right": scan=right+[disk_size-1]+left[::-1]
    else: scan=left[::-1]+[0]+right
    # C-SCAN: move to edge, jump to opposite edge, continue in same direction.
    if direction=="right": cscan=right+[disk_size-1,0]+left
    else: cscan=left[::-1]+[0,disk_size-1]+right[::-1]
    return {"FCFS":measure(fcfs),"SSTF":measure(sstf),
            "SCAN":measure(scan),"C-SCAN":measure(cscan)}
