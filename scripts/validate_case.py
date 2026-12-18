#!/usr/bin/env python3
import sys,pathlib
REQUIRED=["Evidence grade:","Count","Cause:","Decision","Owner","Date:","Success limit","Result:"]
def validate(path):
 text=pathlib.Path(path).read_text(); missing=[r for r in REQUIRED if r not in text]
 return {"valid":not missing,"missing":missing}
if __name__=="__main__":
 r=validate(sys.argv[1]); print(r); raise SystemExit(0 if r["valid"] else 1)
