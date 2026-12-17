"""CSV dedupe cleaner."""
import csv,io
def clean(rows,key=None,lower_keys=True):
    seen=set(); out=[]; dupes=0; blank=0
    for row in rows:
        norm={(k.strip().lower() if lower_keys else k.strip()):(v.strip() if isinstance(v,str) else v) for k,v in row.items()}
        if all(not str(v).strip() for v in norm.values()): blank+=1; continue
        marker=tuple(norm.get(k,"") for k in key) if key else tuple(sorted(norm.items()))
        if marker in seen: dupes+=1; continue
        seen.add(marker); out.append(norm)
    return out,{"kept":len(out),"duplicates_removed":dupes,"blank_removed":blank}
def demo():
    text=" Name , City \n Shabd , Sagwara \nShabd,Sagwara\nRitik, Jaipur \n,\n"
    rows=list(csv.DictReader(io.StringIO(text)))
    cleaned,report=clean(rows)
    for r in cleaned: print(r)
    print(report)
    print("Key dedupe:",clean(cleaned,key=["name"])[1])
if __name__=="__main__": demo()
