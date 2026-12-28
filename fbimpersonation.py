#!/usr/bin/env python3
import argparse,difflib,json,re,sys,unicodedata
def norm(s):return re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower())
def username(url):
    m=re.search(r"facebook\.com/([^/?#]+)",url);return m.group(1).lower() if m else url.lower().strip("@")
def compare(official_name,official_url,suspect_name,suspect_url):
    score=0;reasons=[];sim=difflib.SequenceMatcher(None,norm(official_name),norm(suspect_name)).ratio()
    if suspect_url.rstrip("/")!=official_url.rstrip("/") and sim>0.72:score+=45;reasons.append("Name is very similar but URL is different")
    ou,su=username(official_url),username(suspect_url)
    if ou!=su and difflib.SequenceMatcher(None,ou,su).ratio()>0.7:score+=30;reasons.append("Username is a look-alike of the official username")
    if re.search(r"(official|real|verified|support|help|bd|bangladesh|\d{2,})",suspect_name.lower()) and suspect_url!=official_url:score+=15;reasons.append("Extra trust words/numbers in suspect name")
    if "profile.php?id=" in suspect_url:score+=10;reasons.append("Suspect uses numeric profile URL")
    return {"score":min(100,score),"level":"High impersonation risk" if score>=60 else "Suspicious" if score>=30 else "Lower risk","name_similarity":round(sim,2),"reasons":reasons or ["No strong impersonation signals"]}
def main():
    a=argparse.ArgumentParser();a.add_argument("--official-name",required=True);a.add_argument("--official-url",required=True);a.add_argument("--suspect-name",required=True);a.add_argument("--suspect-url",required=True);x=a.parse_args()
    print(json.dumps(compare(x.official_name,x.official_url,x.suspect_name,x.suspect_url),indent=2));return 0
if __name__=="__main__":sys.exit(main())
