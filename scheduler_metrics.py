"""Preemptive shortest remaining time simulation with latency metrics."""

def analyze(data):
    jobs={name:{"remaining":duration,"original":duration} for name,duration in data["jobs"].items()}
    if any(x["remaining"]<=0 for x in jobs.values()): raise ValueError("Positive durations required")
    timeline=[]; completion={}; now=0
    while len(completion)<len(jobs):
        name=min((k for k,v in jobs.items() if v["remaining"]),key=lambda k:(jobs[k]["remaining"],k))
        timeline.append(name); jobs[name]["remaining"]-=1; now+=1
        if jobs[name]["remaining"]==0: completion[name]=now
    waits={name:completion[name]-job["original"] for name,job in jobs.items()}
    return {"timeline":timeline,"completion":completion,"waiting":waits,
            "mean_wait":sum(waits.values())/max(1,len(waits))}
