#!/usr/bin/env python3
import csv,sys,collections,json,pathlib
def analyze(path):
 rows=list(csv.DictReader(open(path)))
 total=len(rows); counts=collections.Counter(r["cause"] for r in rows)
 minutes=sum(float(r["minutes"]) for r in rows)
 cost=sum(float(r["minutes"])/60*float(r["cost_per_hour"]) for r in rows)
 return {"total":total,"top_cause":counts.most_common(1)[0][0],"top_count":counts.most_common(1)[0][1],"top_percent":round(counts.most_common(1)[0][1]/total*100,1) if total else 0,"red_line_causes":[c for c,n in counts.items() if total and n/total>0.10],"agent_hours":round(minutes/60,1),"monthly_cost_if_weekly":round(cost*4.33)}
if __name__=="__main__":
 print(json.dumps(analyze(sys.argv[1] if len(sys.argv)>1 else "data/synthetic/signals.csv"),indent=2))
