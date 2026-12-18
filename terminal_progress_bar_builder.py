"""Terminal progress bar builder."""
STYLES={"blocks":("#","-"),"shades":("█","░"),"arrows":("="," ")}
def bar(done,total,width=30,style="blocks"):
    frac=min(1,done/total) if total else 1; filled=int(width*frac)
    full,empty=STYLES[style]
    return f"[{full*filled}{empty*(width-filled)}] {frac*100:5.1f}% {done}/{total}"
def eta(done,total,elapsed):
    if not done: return None
    return round(elapsed/done*(total-done),1)
def spinner(frame): return "|/-\\"[frame%4]
def demo():
    for done in (0,25,50,75,100):
        print(bar(done,100),bar(done,100,20,"shades"),"ETA",eta(done,100,done*0.1),"s")
    print("Spinner:",[spinner(i) for i in range(8)])
if __name__=="__main__": demo()
