const [stops,patterns,trips]=data, a=stops.indexOf(v.a), b=stops.indexOf(v.b),
at=+v.h*3600+(+v.m)*60, clock=t=>String(Math.floor(t/3600)%24).padStart(2,"0")+":"+String(Math.floor(t/60)%60).padStart(2,"0")+(t>=86400?" +1":""),
matches=[]
for(const [day,k,dep,arr] of trips){
 if(day!==v.d) continue
 const route=patterns[k],i=route.indexOf(a),j=route.indexOf(b)
 if(i<0||j<=i) continue
 matches.push([dep[i],(arr.length?arr:dep)[j],stops[route[route.length-1]]])
}
matches.sort((u,w)=>u[0]-w[0])
const left=matches.filter(r=>r[0]>=at), last=matches[matches.length-1],note="RTA snapshot dated 20 Nov 2026. Check current trains and station access with RTA. Allow extra time. +1 means next day.",
items=(left.length?left.slice(0,6):matches.slice(-3)).map(([t,u,name])=>[clock(t),clock(u),name,f((u-t)/60,1)])
view([["Next direct",left.length?clock(left[0][0]):"—"],["Last direct",last?clock(last[0]):"—"],["Trains left",left.length]],
(v.a===v.b?"Choose two different stations. ":!last?"No direct train in the file. A transfer may be possible. ":!left.length?"No later direct departure. Showing the final three earlier trains. ":v.a+" to "+v.b+" · departures from "+clock(at)+" on the "+v.d+" schedule. ")+note,
["Depart","Arrive","Train to","Ride · min"],items)
