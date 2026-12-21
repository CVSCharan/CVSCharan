#!/usr/bin/env python3
"""Generate cumulative language-share curves from public repositories."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from html import escape
from pathlib import Path
import os, json, time, urllib.error, urllib.parse, urllib.request

LOGIN = "CVSCharan"
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "github-languages.svg"
API = "https://api.github.com"
COLORS = ["#67e8f9", "#a78bfa", "#34d399", "#fbbf24", "#fb7185", "#94a3b8"]
W, H = 1040, 430
X0, Y0, X1, Y1 = 88, 112, 990, 320

def api_json(path, token):
    headers = {"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"CVSCharan-profile-language-chart"}
    if token: headers["Authorization"] = f"Bearer {token}"
    for attempt in range(5):
        try:
            req = urllib.request.Request(API + path, headers=headers)
            with urllib.request.urlopen(req, timeout=35) as response: return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404: return {}
            if error.code in (403,429,502,503) and attempt < 4:
                time.sleep(2 ** attempt); continue
            raise

def get_repositories(token):
    result, page = [], 1
    while True:
        batch = api_json(f"/users/{LOGIN}/repos?type=owner&sort=created&direction=asc&per_page=100&page={page}", token)
        if not batch: break
        result.extend(r for r in batch if not r.get("fork") and not r.get("private",False) and r.get("visibility","public")=="public")
        if len(batch) < 100: break
        page += 1
    return sorted(result, key=lambda r:(r.get("created_at",""),r.get("full_name","")))

def get_languages(repo, token):
    name = urllib.parse.quote(repo["full_name"], safe="/")
    return repo["full_name"], api_json(f"/repos/{name}/languages", token)

def curve(points):
    if len(points)<2: return ""
    d=[f"M {points[0][0]:.1f},{points[0][1]:.1f}"]
    for i in range(len(points)-1):
        p0,p1,p2,p3=points[max(0,i-1)],points[i],points[i+1],points[min(len(points)-1,i+2)]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6)
        c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d.append(f"C {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    return " ".join(d)

def main():
    token=os.environ.get("GITHUB_TOKEN")
    repos=get_repositories(token)
    if not repos: raise SystemExit("No public non-fork repositories returned.")
    maps={}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures=[pool.submit(get_languages,r,token) for r in repos]
        for future in as_completed(futures):
            name,languages=future.result(); maps[name]=languages or {}
    totals=Counter()
    for r in repos: totals.update(maps.get(r["full_name"],{}))
    top=[name for name,_ in totals.most_common(5)]
    if not top: raise SystemExit("No language byte data returned.")
    names=top+["Other"]
    cumulative=Counter(); total_bytes=0; history={n:[] for n in names}
    for r in repos:
        data=maps.get(r["full_name"],{}); cumulative.update(data); total_bytes+=sum(data.values())
        if not total_bytes: continue
        tracked=sum(cumulative[n] for n in top)
        for n in top: history[n].append(cumulative[n]/total_bytes*100)
        history["Other"].append(max(0,(total_bytes-tracked)/total_bytes*100))
    n=len(history[top[0]])
    indexes=sorted(set(round(i*(n-1)/max(1,min(47,n-1))) for i in range(min(48,n))))
    cw, ch=X1-X0, Y1-Y0
    out=[
      f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
      '<title id="title">Programming language mix across public repositories</title>',
      '<desc id="desc">Smoothed cumulative language-share curves. Repositories are ordered by creation date; each point adds another repository.</desc>',
      '<defs><linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1220"/><stop offset="1" stop-color="#09090b"/></linearGradient><filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.4" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
      f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#panel)" stroke="#27272a"/>',
      '<circle cx="29" cy="29" r="4" fill="#67e8f9"/>',
      '<text x="43" y="33" fill="#a1a1aa" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="10" font-weight="700" letter-spacing="1.8">LANGUAGE SIGNAL / PUBLIC REPOSITORIES</text>',
      '<text x="28" y="70" fill="#f8fafc" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="22" font-weight="700">How my language mix evolved</text>',
      f'<text x="{W-28}" y="34" text-anchor="end" fill="#94a3b8" font-family="ui-monospace,monospace" font-size="10">{len(repos)} REPOSITORIES · {len(totals)} LANGUAGES</text>',
      '<text x="28" y="91" fill="#71717a" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="10">Cumulative share of code bytes as repositories are added in creation-date order</text>'
    ]
    for tick in (0,25,50,75,100):
        y=Y1-tick/100*ch
        out += [f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#334155" stroke-opacity=".42" stroke-dasharray="3 6"/>',
                f'<text x="{X0-14}" y="{y+3:.1f}" text-anchor="end" fill="#71717a" font-family="ui-monospace,monospace" font-size="9">{tick}%</text>']
    for si,name in enumerate(names):
        vals=history[name]; pts=[]
        for idx in indexes:
            x=X0+idx/max(1,n-1)*cw; y=Y1-vals[idx]/100*ch; pts.append((x,y))
        color=COLORS[si]; sw=3 if name!="Other" else 1.8; opacity=".92" if name!="Other" else ".65"
        out.append(f'<path d="{curve(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}" filter="url(#glow)"/>')
        out.append(f'<circle cx="{X1}" cy="{pts[-1][1]:.1f}" r="3.5" fill="{color}" stroke="#09090b" stroke-width="1.5"/>')
    out += [f'<text x="{X0}" y="{Y1+25}" fill="#a1a1aa" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="10">EARLIEST REPOSITORIES</text>',
            f'<text x="{X1}" y="{Y1+25}" text-anchor="end" fill="#a1a1aa" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="10">MOST RECENT REPOSITORIES</text>']
    for i,name in enumerate(names):
        col=i%3; row=i//3; x=30+col*330; y=389+row*20; color=COLORS[i]
        label=escape(f"{name}  {history[name][-1]:.1f}%")
        out += [f'<line x1="{x}" y1="{y-3}" x2="{x+20}" y2="{y-3}" stroke="{color}" stroke-width="3" stroke-linecap="round"/>',
                f'<text x="{x+28}" y="{y}" fill="#d4d4d8" font-family="Inter,ui-sans-serif,system-ui,sans-serif" font-size="10">{label}</text>']
    out.append("</svg>")
    OUTPUT.parent.mkdir(parents=True,exist_ok=True); OUTPUT.write_text("\n".join(out),encoding="utf-8")
    print(f"Generated language chart from {len(repos)} public non-fork repositories.")

if __name__=="__main__": main()
