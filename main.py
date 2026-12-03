import json,os,re,sys
W=re.compile(r"[^\W_]+")
M={"happy":"yay wonderful delighted celebrate glad sunshine".split(),"sad":"sorry hug comfort gentle tissues heart".split(),"tired":"rest nap cozy recharge cheer pillow".split(),"anxious":"breathe steady safe calm slowly grounded".split(),"angry":"vent unfair fuming rant frustrating steam".split(),"excited":"thrilling buzzing woohoo eager ecstatic hype".split(),"lonely":"company together friend beside alone visit".split(),"bored":"game puzzle adventure explore riddle quest".split()}
def words(s):return W.findall(s)
def names(s):return[w for w in words(s) if w!="I" and w[0].isupper()]
def run(d):
 n=d["name"];h=d.get("history",[]);msg=d["message"]
 mw={w.lower() for w in words(msg) if len(w)>=3}
 rec=[]
 for l in h:
  if l.startswith("user: "):
   t=l[6:]
   if any(len(w)>=3 and w.lower() in mw for w in words(t)):
    for x in names(t):
     if x not in rec:rec.append(x)
 tail=["always here for you","here with you always","always by your side"][len(h)%3]
 r=f"{n}, {M[d['mood']][0]}! i am {tail}."
 if rec:r+=f" i remember {' and '.join(rec)}."
 cl=[l[11:] for l in h if l.startswith("companion: ")]
 if cl and [w.lower() for w in words(r)]==[w.lower() for w in words(cl[-1])]:r+=" again."
 return{"reply":r,"remember":["mentioned "+x for x in dict.fromkeys(names(msg))][:10]}
def main():
 o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 args=[a for a in sys.argv[1:] if a.endswith(".in")]
 if args:pairs=[(a,os.path.join(o,os.path.basename(a)[:-3]+".out")) for a in args]
 else:
  d=os.environ.get("MAKEFUN_INPUT_DIR","/input")
  pairs=[(os.path.join(d,f),os.path.join(o,f[:-3]+".out")) for f in sorted(os.listdir(d)) if f.endswith(".in")] if os.path.isdir(d) else []
 if not pairs:
  line=sys.stdin.readline()
  if line.strip():print(json.dumps(run(json.loads(line))))
  return
 os.makedirs(o,exist_ok=True)
 for i,p in pairs:
  with open(i,encoding="utf-8") as f:c=json.load(f)
  with open(p,"w",encoding="utf-8") as f:f.write(json.dumps(run(c))+"\n")
main()
