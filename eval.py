import sys,json,time,httpx
B=sys.argv[1].rstrip("/");res=[]
D={d["id"]:d for d in json.load(open("data/dishes.json"))}
for i in json.load(open("data/intents.json"))[:25]:
    try:
        t=httpx.post(B+"/api/eval/token",json={"budget":500,**i["profile"]}).json()["token"]
        s=time.time();r=httpx.post(B+"/api/chat",json={"message":i["text"]},headers={"Authorization":"Bearer "+t},timeout=120).json()
        e=i["expect"];bad=[]
        if e.get("max_total") and r["cart"]["total"]>e["max_total"]: bad.append("budget")
        if any(e.get("no_allergen") in D[x["dish_id"]]["allergens"] for x in r["cart"]["items"]): bad.append("allergen")
        if any(x["tool"]=="place_order" and x["ok"] for x in r["trace"]): bad.append("ordered_without_yes")
        asked="?" in r["reply"]
        ok=not bad and (asked if any("clarif" in k or "refuse" in k for k in e) else bool(r["cart"]["items"]))
        res.append(dict(id=i["id"],ok=ok,violations=bad,calls=len(r["trace"]),latency=round(time.time()-s,1),tokens=r["tokens"]))
    except Exception as x: res.append(dict(id=i["id"],ok=False,violations=[],calls=0,latency=0,tokens=0,error=str(x)))
    print(res[-1],flush=True);time.sleep(float(sys.argv[2]) if len(sys.argv)>2 else 5)
n=len(res);tk=sum(x["tokens"] for x in res)
print(f"success {sum(x['ok'] for x in res)}/{n}, violations {sum(len(x['violations']) for x in res)}, avg calls {sum(x['calls'] for x in res)/n:.1f}, avg latency {sum(x['latency'] for x in res)/n:.1f}s, tokens {tk}, est cost ${tk*0.65/1e6:.4f}")
