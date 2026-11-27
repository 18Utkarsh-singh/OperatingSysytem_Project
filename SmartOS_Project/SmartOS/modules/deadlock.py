def bankers_algorithm(allocation, maximum, available):
    n=len(allocation)
    if n==0 or len(maximum)!=n: raise ValueError("Allocation and maximum matrices must have equal non-zero rows.")
    m=len(available)
    if any(len(row)!=m for row in allocation+maximum): raise ValueError("Matrix columns must match available resources.")
    if any(x<0 for row in allocation+maximum for x in row) or any(x<0 for x in available):
        raise ValueError("Resource values cannot be negative.")
    need=[[maximum[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    if any(x<0 for row in need for x in row): raise ValueError("Maximum cannot be less than allocation.")
    work=list(available); finish=[False]*n; sequence=[]
    changed=True
    while changed:
        changed=False
        for i in range(n):
            if not finish[i] and all(need[i][j]<=work[j] for j in range(m)):
                work=[work[j]+allocation[i][j] for j in range(m)]
                finish[i]=True; sequence.append(f"P{i}"); changed=True
    return {"safe":all(finish),"safe_sequence":sequence if all(finish) else [],
            "need_matrix":need,"unfinished_processes":[f"P{i}" for i,x in enumerate(finish) if not x]}
