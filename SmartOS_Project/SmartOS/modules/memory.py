def allocate_memory(block_sizes, process_sizes):
    if any(int(x)<0 for x in block_sizes+process_sizes):
        raise ValueError("Memory sizes cannot be negative.")
    results={}
    for strategy in ("First Fit","Best Fit","Worst Fit"):
        free=list(map(int,block_sizes)); rows=[]
        for i,size in enumerate(map(int,process_sizes),1):
            candidates=[j for j,b in enumerate(free) if b>=size]
            chosen=None
            if candidates:
                if strategy=="First Fit": chosen=candidates[0]
                elif strategy=="Best Fit": chosen=min(candidates,key=lambda j:free[j])
                else: chosen=max(candidates,key=lambda j:free[j])
                free[chosen]-=size
            rows.append({"Process":f"P{i}","Size":size,
                         "Allocated block":(chosen+1 if chosen is not None else "Not allocated"),
                         "Remaining in block":(free[chosen] if chosen is not None else "-")})
        results[strategy]=rows
    return results
