"""Recreate Taza's tables, interface data and artwork. Python 3.9+."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Compare generated files without writing")


def check(test, detail):
    if not test:
        raise ValueError(detail)


def save(name, s):
    if args.check:
        check((root/name).read_bytes() == s.encode(), "Mismatch in "+name)
    else:
        (root/name).write_bytes(s.encode())


def js(name, data):
    save(name, json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))+"\n")


def table(name, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    save(name+".csv", buf.getvalue())
    if name == "data":
        js("records.json", rows)


ink, gray, teal, orange, grid = "#10293f", "#456077", "#006f6a", "#bd4918", "#dce6ec"
art = []


def text(x, y, s, size=19, color=ink, bold=False, align="start"):
    art.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}">{escape(str(s))}</text>')


def rect(x, y, w, h, color):
    art.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')


def start(title, subtitle, height):
    art.clear()
    art.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="{height}" viewBox="0 0 1060 {height}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>')
    art.append('<g font-family="Arial,Helvetica,sans-serif">')
    rect(0, 0, 1060, height, "#ffffff")
    rect(40, 28, 52, 6, orange)
    text(40, 80, title, 32, ink, True)
    text(40, 119, subtitle, 20, gray)
    rect(40, height-67, 980, 1, grid)
    text(40, height-27, "Taza · taza.ae", 19, teal, True)
    text(1020, height-27, credit, 17, gray, False, "end")


def finish(name):
    save(name+".svg", "\n".join(art)+"\n</g></svg>\n")


def bars(name, title, subtitle, values, unit="", digits=1, highlight=(), note=""):
    h = 243+len(values)*44+(45 if note else 0)
    start(title, subtitle, h)
    scale = 597 / max(x for k,x in values)
    for i,(key, x) in enumerate(values):
        y = 169+44*i
        color = orange if key in highlight else teal
        text(40, y+6, key, 19, ink, True)
        rect(279, y-12, 599, 24, "#ecf1f4")
        rect(279, y-12, x*scale, 24, color)
        text(1015, y+7, f"{x:,.{digits}f}"+unit, 20, color, True, "end")
    if note:
        text(40, h-96, note, 18, ink)
    finish(name)


import itertools
import math
import re
import statistics
import zipfile

credit = "Roads and Transport Authority · Dubai Metro GTFS dated 20 November 2026"
parser.add_argument("--gtfs",type=Path,help="Optional original RTA Full_GTFS_20-Nov-2026.zip")
args = parser.parse_args()
codes={"T5":"Mon–Thu","T6":"Friday","T2":"Saturday","T3":"Sunday"}


def clean(name):
    s = re.sub(r"\s+Metro Station\s+\d+$", "", name, flags=re.I)
    return s.replace("  (Green Line )", "").replace("/ ", "/").strip().replace("EXPO","EXPO 2020")


def seconds(s):
    h,m,t = map(int,s.split(":"))
    return h*3600+m*60+t


def clock(t):
    return f"{t//3600:02}:{t//60%60:02}:{t%60:02}"


def extract(path):
    check(hashlib.sha256(path.read_bytes()).hexdigest()=="1ef659367ac74a0ff2426d6bb3f7843b93a99c2965d0688a910efb1c7bac276d","GTFS version")
    with zipfile.ZipFile(path) as z:
        def read(file):
            return csv.DictReader(io.TextIOWrapper(z.open(file+".txt"), encoding="utf-8-sig"))
        routes={r["route_id"]:r["route_short_name"] for r in read("routes") if r["route_type"]=="1"}
        stations={r["stop_id"]:clean(r["stop_name"]) for r in read("stops")}
        trips={r["trip_id"]:r for r in read("trips") if r["route_id"] in routes}
        flags = {r["service_id"]:"".join(list(r.values())[1:8]) for r in read("calendar")}
        check([flags[k] for k in codes]==["1111000","0000100","0000010","0000001"],"Check calendars")
        events=defaultdict(list)
        for r in read("stop_times"):
            key=r["trip_id"]
            if key in trips:
                check(r["pickup_type"]==r["drop_off_type"]=="0","Check restricted boarding")
                events[key].append((int(r["stop_sequence"]),stations[r["stop_id"]],
                                    seconds(r["departure_time"]),seconds(r["arrival_time"])))
        result=[]
        for key,trip in trips.items():
            seq=sorted(events[key])
            result.append(dict(service=trip["service_id"], line=routes[trip["route_id"]],
                               stops="|".join(v[1] for v in seq), departures=" ".join(str(v[2]) for v in seq),
                               arrivals=" ".join(str(v[3]) for v in seq)))
        return result


if args.gtfs:
    table("inputs/metro",extract(args.gtfs))
with (root/"inputs/metro.csv").open(encoding="utf-8") as fh:
    trains=list(csv.DictReader(fh))
stations=sorted({s for t in trains for s in t["stops"].split("|")})
check(len(stations)==53 and len(trains)==3937,"Station or trip count")
station_ids={s:i for i,s in enumerate(stations)}
patterns, trips, times, branch = {},[],defaultdict(list),defaultdict(list)
for train in trains:
    day=codes[train["service"]]
    stops=train["stops"].split("|")
    dep=list(map(int,train["departures"].split()))
    arr=list(map(int,train["arrivals"].split()))
    check(len(stops)==len(set(stops))==len(dep)==len(arr),"Duplicate or missing stop")
    check(all(dep[i]<arr[i+1] for i in range(len(stops)-1)),"Time order")
    key=tuple(station_ids[s] for s in stops)
    pattern=patterns.setdefault(key,len(patterns))
    trips.append([day,pattern,dep,arr if arr!=dep else []])
    for i,origin in enumerate(stops[:-1]):
        for j in range(i+1,len(stops)):
            times[day,origin,stops[j]].append((dep[i],arr[j]))
        if "Airport Terminal 3"==origin and "Business Bay" in stops[i+1:]:
            branch[day,stops[-1]].append(dep[i])
js("interactive.json",[stations,list(patterns),trips])
js("controls.json",[["a","From",stations,"Airport Terminal 3"],["b","Direct destination",stations,"EXPO 2020"],
                    ["d","Service day",list(codes.values()),"Mon–Thu"],
                    ["h","Hour in Dubai · 24 = midnight",[str(v) for v in range(5,26)],"22"],
                    ["m","Minute",{"min":0,"max":59,"step":1},"45"]])
rows=[]
for day in codes.values():
    for a,b in itertools.permutations(stations,2):
        if (day,a,b) not in times:
            continue
        events=sorted(times[day,a,b])
        departures=[t for t,_ in events]
        diff=[b-a for a,b in zip(departures,departures[1:])]
        check(min(diff)>0,"Duplicate departure")
        rows.append(dict(day=day,origin=a,destination=b,trains=len(events),first=clock(departures[0]),last=clock(departures[-1]),
                         final_arrival=clock(events[-1][1]),median_ride_min=round(statistics.median(arr-dep for dep,arr in events)/60,2),
                         median_gap_min=round(statistics.median(diff)/60,2),longest_gap_min=round(max(diff)/60,2),
                         after_2300=sum(t>=23*3600 for t in departures)))
table("data",rows)
groups=[]
for (day,terminus), values in sorted(branch.items()):
    groups.append(dict(day=day,terminal=terminus,trains=len(values),first=clock(min(values)),last=clock(max(values)),
                       morning_0700_0900=sum(7*3600<=t<9*3600 for t in values),
                       evening_1700_1900=sum(17*3600<=t<19*3600 for t in values)))
table("branches",groups)

summary=[]
for day in codes.values():
    subset=[r for r in rows if r["day"]==day]
    close=25 if day=="Friday" else 24
    summary.append(dict(day=day,direct_pairs=len(subset),trips=sum(t[0]==day for t in trips),
                        first_after_0830=sum(r["first"]>"08:30:00" for r in subset),
                        last_before_2300=sum(r["last"]<"23:00:00" for r in subset),
                        last_before_2330=sum(r["last"]<"23:30:00" for r in subset),
                        last_before_midnight=sum(r["last"]<"24:00:00" for r in subset),
                        last_60min_before_close=sum(seconds(r["last"])<=(close-1)*3600 for r in subset),
                        last_30min_before_close=sum(seconds(r["last"])<=(close*3600-1800) for r in subset)))
table("days",summary)


reach=[]
for day in codes.values():
    cutoff=(25 if day=="Friday" else 24)*3600
    subset=[r for r in rows if r["day"]==day]
    for lead in (90,75,60,45,30,20,15,10,5,0):
        t=cutoff-60*lead
        at=[r for r in subset if seconds(r["last"])>=t]
        degrees=Counter(r["origin"] for r in subset)
        origins=Counter(r["origin"] for r in at)
        reach.append(dict(day=day,minutes_before_close=lead,at=clock(t),available=len(at),
                          unavailable=len(subset)-len(at),coverage_pct=round(100*len(at)/len(subset),4),
                          equal_origin_pct=round(100*statistics.mean(origins[k]/degrees[k] for k in degrees),4),
                          origins_with_service=len(origins),origins_full=sum(origins[k]==degrees[k] for k in degrees)))
table("coverage",reach)
check(len(rows)==6080 and summary[0]["last_before_2300"]==388,"Check headline")
start("Which direct trips still have a train left?",
      "Monday–Thursday · share of 1,520 station pairs with a departure at or after the time shown",590)
for i in range(5):
    rect(90,445-i*66,925,1,grid)
    text(77,451-i*66,str(i*25)+"%",18,gray,False,"end")
for i,r in enumerate(reach[:10]):
    x=139+i*92
    height=r["coverage_pct"]*2.64
    color=orange if i==4 else teal
    rect(x-30,445-height,60,height,color)
    text(x,433-height,f"{r['coverage_pct']:.1f}%",18,color,True,"middle")
    text(x,478,r["at"][:5],18,ink,True,"middle")
text(40,510,"Every direction counts separately. Direct scheduled journeys only. Check the current RTA timetable.",17,gray)
finish("chart")
bars("branches","From Terminal 3, the next train may stop short",
     "Direct trains on a Monday–Thursday service day, by destination from Airport Terminal 3",
     [(s,len(times["Mon–Thu","Airport Terminal 3",s])) for s in
      ("Business Bay","Al Fardan Exchange","DMCC","National Paints","Life Pharmacy","EXPO 2020")],
     digits=0,highlight=["EXPO 2020","Life Pharmacy"],
     note="Many trains serve several of these stations. The bars overlap and should not be added.")
origins=["EXPO 2020","Life Pharmacy","DMCC","Mall of the Emirates","Business Bay","BurJuman","Union"]
start("The last direct train to Airport Terminal 3",
      "Scheduled departure from each station, Monday–Thursday · Dubai local time",593)
for i in range(6):
    x=292+119*i
    rect(x,173,1,316,grid)
    text(x,158,clock(81000+900*i)[:5],17,gray,False,"middle")
for i,s in enumerate(origins):
    t=max(times["Mon–Thu",s,"Airport Terminal 3"])[0]
    x=292+(t-81000)*119/900
    y=199+45*i
    text(40,y+7,s,19,ink,True)
    rect(292,y-2,x-292,4,grid)
    rect(x-7,y-7,14,14,teal if t>=82800 else orange)
    text(x+18,y+7,clock(t)[:5],19,ink,True)
text(40,510,"Times show the departure minute in the November snapshot. Allow extra time and check RTA before travel.",17,gray)
finish("airport")
print(len(rows), "direct station pair comparisons verified")
