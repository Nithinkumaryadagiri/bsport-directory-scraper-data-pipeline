"""Synthetic learning demo: Directory Scraper Data Pipeline. Standard library only."""
import re
def clean(records):
    """Normalise scraped studio records, drop duplicates and flag incomplete rows. No live scraping."""
    seen=set(); accepted=[]; flagged=[]
    for r in records:
        name=re.sub(r"\s+"," ",r.get("name","").strip().lower())
        city=r.get("city","").strip().lower(); email=r.get("email","").strip().lower()
        key=(name,city)
        if not name or key in seen: flagged.append({"name":name,"reason":"duplicate_or_missing_name"}); continue
        seen.add(key)
        issues=[]
        if email and "@" not in email: issues.append("bad_email")
        if not r.get("website"): issues.append("no_website")
        accepted.append({"name":name.title(),"city":city.title(),"email":email,"issues":issues})
    return {"accepted":accepted,"flagged":flagged,"quality_rate":round(len(accepted)/len(records),3) if records else 0}
def demo():
    return clean([{"name":"  Yoga  Flow ","city":"Barcelona","email":"Hi@YogaFlow.es","website":"yogaflow.es"},
      {"name":"yoga flow","city":"barcelona","email":"","website":""},
      {"name":"Pilates Lab","city":"Madrid","email":"bad-email","website":""}])

if __name__=='__main__':
    print(demo())
