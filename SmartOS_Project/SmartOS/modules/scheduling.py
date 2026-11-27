def _validate(processes):
    if not processes:
        raise ValueError("At least one process is required.")
    seen = set()
    for p in processes:
        if not all(k in p for k in ("Process", "Arrival", "Burst")):
            raise ValueError("Each process needs Process, Arrival and Burst fields.")
        name = str(p["Process"])
        if not name or name in seen:
            raise ValueError("Process names must be non-empty and unique.")
        seen.add(name)
        if int(p["Arrival"]) < 0 or int(p["Burst"]) <= 0:
            raise ValueError("Arrival must be >= 0 and Burst must be > 0.")
        int(p.get("Priority", 0))
    return [{"Process":str(p["Process"]), "Arrival":int(p["Arrival"]),
             "Burst":int(p["Burst"]), "Priority":int(p.get("Priority",0))} for p in processes]

def _metrics(processes, completion):
    rows=[]
    for p in processes:
        tat=completion[p["Process"]]-p["Arrival"]
        wt=tat-p["Burst"]
        rows.append({"Process":p["Process"],"Arrival":p["Arrival"],"Burst":p["Burst"],
                     "Completion":completion[p["Process"]],"Turnaround":tat,"Waiting":wt})
    return {"processes":rows,
            "average_waiting_time":sum(r["Waiting"] for r in rows)/len(rows),
            "average_turnaround_time":sum(r["Turnaround"] for r in rows)/len(rows)}

def _non_preemptive(ps, key):
    pending=ps[:]; time=0; completion={}
    while pending:
        ready=[p for p in pending if p["Arrival"]<=time]
        if not ready:
            time=min(p["Arrival"] for p in pending); ready=[p for p in pending if p["Arrival"]<=time]
        chosen=min(ready,key=key)
        time+=chosen["Burst"]; completion[chosen["Process"]]=time; pending.remove(chosen)
    return _metrics(ps,completion)

def _round_robin(ps, quantum):
    if quantum <= 0: raise ValueError("Time quantum must be positive.")
    remaining={p["Process"]:p["Burst"] for p in ps}
    by_arrival=sorted(ps,key=lambda p:p["Arrival"])
    queue=[]; i=0; time=0; completion={}
    while i<len(by_arrival) or queue:
        if not queue and i<len(by_arrival) and time<by_arrival[i]["Arrival"]:
            time=by_arrival[i]["Arrival"]
        while i<len(by_arrival) and by_arrival[i]["Arrival"]<=time:
            queue.append(by_arrival[i]); i+=1
        p=queue.pop(0); run=min(quantum,remaining[p["Process"]]); time+=run
        remaining[p["Process"]]-=run
        while i<len(by_arrival) and by_arrival[i]["Arrival"]<=time:
            queue.append(by_arrival[i]); i+=1
        if remaining[p["Process"]]>0: queue.append(p)
        else: completion[p["Process"]]=time
    return _metrics(ps,completion)

def run_scheduling(processes, quantum=2):
    ps=_validate(processes)
    return {
        "FCFS":_non_preemptive(ps,lambda p:(p["Arrival"],ps.index(p))),
        "SJF (non-preemptive)":_non_preemptive(ps,lambda p:(p["Burst"],p["Arrival"])),
        "Priority (non-preemptive)":_non_preemptive(ps,lambda p:(p["Priority"],p["Arrival"])),
        "Round Robin":_round_robin(ps,int(quantum))
    }
