import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams["font.family"]="Liberation Serif"
def canvas(w=10,h=6):
    f,a=plt.subplots(figsize=(w,h)); a.set_xlim(0,100); a.set_ylim(0,100); a.axis("off"); return f,a
def box(a,x,y,t,w=17,h=11,fs=10):
    a.add_patch(plt.Rectangle((x-w/2,y-h/2),w,h,fc="white",ec="black",zorder=2)); a.text(x,y,t,ha="center",va="center",fontsize=fs,zorder=3)
def link(a,p,q,t="",s="-"):
    a.annotate("",xy=q,xytext=p,arrowprops=dict(arrowstyle="<->",ls=s,color="black"),zorder=1)
    if t: a.text((p[0]+q[0])/2,(p[1]+q[1])/2+2,t,fontsize=8,ha="center",bbox=dict(fc="white",ec="none",pad=.5),zorder=4)
def save(f,n): f.savefig(f"../diagrams/{n}.png",dpi=170,bbox_inches="tight"); plt.close(f)
def arch(n,title,radio,mid,core,midlab):
    f,a=canvas(8.6,6.4)
    ys=[82,62,42,22]
    for y,r,m in zip(ys,radio,mid):
        box(a,7,y,"MS / UE",11,8); box(a,27,y,r,21,13,9); box(a,52,y,m,20,13,9)
        link(a,(12.5,y),(16.5,y),"Uu"); link(a,(37.5,y),(42,y),midlab)
        link(a,(62,y),(68,52))
    box(a,77,52,core,18,36,9); box(a,93.5,68,"GMSC role:\nP-GW / IMS\nMGCF",12,16,9); box(a,93.5,30,"PSTN,\nInternet,\nPSAP 112",12,16,9)
    link(a,(86,58),(87.5,65),"SGi"); link(a,(93.5,60),(93.5,38))
    a.add_patch(plt.Rectangle((15,8),73,88,fill=False,ls="--")); a.text(52,11,"PLMN boundary (home operator)",ha="center",fontsize=10)
    a.set_title(title,fontsize=13); save(f,n)
core="Core (NSS equivalent)\n\nMME/AMF\n(MSC + VLR)\nHSS/UDM (HLR)\nAuC (in HSS)\nEIR\nS-GW / UPF"
arch("arch_S1","S1: Distributed macro sites + in-building DAS",
 ["Expressway macro\nsectors (12 sites)","Tunnel RRUs (4)","Terminal DAS remotes\n(IT and DT)","Apron, cargo, fire\nmacro sectors"],
 ["Roadside eNodeB\n(BTS + BSC role)","Portal eNodeB","In-building eNodeB\n(DAS source)","Airport eNodeB"],core,"fibre")
arch("arch_S2","S2: Centralised RAN with one baseband hub",
 ["Roadside RRHs","Tunnel RRHs (4)","Terminal RRHs","Apron, cargo, fire\nRRHs"],["Fronthaul ring\n10G WDM"]*2+["Fronthaul\n8 x 10G to IT"]+["Fronthaul ring\n10G WDM"],
 "BBU hotel\n(scheduler, X2, CoMP)\n\nS1 backhaul to\nMME, HSS, EIR,\nS-GW","CPRI")
arch("arch_S3","S3: Neutral-host small cells + local core + macro overlay",
 ["Macro overlay\nexpressway","Tunnel RRUs","Indoor small cells\n(MOCN, shared)","Apron, fire macro"],
 ["Roadside eNodeB","Portal eNodeB","Local edge node:\nsmall-cell GW,\nMME + UPF","Airport eNodeB"],
 "Operator core\nMME, HSS, AuC,\nEIR, S-GW\n\n(other tenants:\nown cores)","S1")
def seq(n,title,ents,msgs,h=7):
    f,a=canvas(8.6,h); xs=[8+i*84/(len(ents)-1) for i in range(len(ents))]
    for x,e in zip(xs,ents): box(a,x,95,e,13,7,9); a.plot([x,x],[2,91],"k:",lw=.8)
    for i,(s,d,t) in enumerate(msgs):
        y=86-i*(82/(len(msgs)-1)); a.annotate("",xy=(xs[d],y),xytext=(xs[s],y),arrowprops=dict(arrowstyle="->",color="black"))
        a.text((xs[s]+xs[d])/2,y+.8,f"{i+1}. {t}",ha="center",fontsize=8.5,bbox=dict(fc="white",ec="none",pad=.3))
    a.set_title(title,fontsize=13); save(f,n)
seq("msc_handover","Inter-MME S1 handover: expressway cell to airport cell",["UE (bus)","Source eNB","Source MME","Target MME","Target eNB"],
 [(1,0,"Measurement control"),(0,1,"Measurement report (A3 event)"),(1,2,"Handover required"),(2,3,"Forward relocation request"),(3,4,"Handover request (reserve)"),(4,3,"Request acknowledge"),(3,2,"Forward relocation response"),(2,1,"Handover command"),(1,0,"RRC reconfiguration"),(0,4,"Random access + reconfiguration complete"),(4,3,"Handover notify"),(3,2,"Relocation complete"),(2,1,"UE context release")])
seq("flow_emergency","Mobile-originated emergency call from a boarding gate",["UE","eNB","MME","HSS/AuC","IMS / GMSC","PSAP"],
 [(0,1,"Preamble (PRACH)"),(1,0,"Random access response"),(0,1,"RRC request, cause = emergency"),(1,0,"RRC setup (channel assigned)"),(0,2,"Service request"),(2,3,"Authentication data request"),(3,2,"Authentication vectors"),(2,0,"Challenge / security mode"),(2,1,"Initial context + priority bearer"),(0,4,"SIP INVITE (sos)"),(4,5,"Call routed to PSAP"),(5,0,"Answer: voice connected")])
seq("flow_roaming","International traveller: PLMN selection and registration",["UE","Visited eNB","Visited MME (VLR)","Home HSS (HLR)","Visited S-GW"],
 [(1,0,"SIB1 broadcasts PLMN identity"),(0,1,"Select permitted PLMN, RRC setup"),(1,2,"Attach request (IMSI/GUTI)"),(2,3,"Authentication info request (S6a)"),(3,2,"Vectors"),(2,0,"Mutual authentication (AKA)"),(2,3,"Update location"),(3,2,"Subscription profile"),(2,4,"Create session"),(2,0,"Attach accept, TAI list")])
f,a=canvas(9,5.6)
cols=[(6,["NAS","RRC","PDCP","RLC","MAC","PHY"]),(23,["","RRC","PDCP","RLC","MAC","PHY"]),(36,["","S1AP","SCTP","IP","L2","L1"]),(56,["NAS","S1AP","SCTP","IP","L2","L1"]),(69,["","S6a","SCTP","IP","L2","L1"]),(92,["","S6a","SCTP","IP","L2","L1"])]
for x,t in ((6,"UE"),(29.5,"eNodeB"),(62.5,"MME"),(92,"HSS/UDM")): a.text(x,95,t,ha="center",fontsize=12)
for x,l in cols:
    for i,t in enumerate(l):
        if t: box(a,x,84-i*13,t,11.5,11)
for p,q,t in ((11.8,17.2,"Uu"),(41.8,50.2,"S1-MME"),(74.8,86.2,"S6a")): link(a,(p,19),(q,19),t)
a.text(50,4,"5G mapping: Uu / N2 (NG-AP) / AMF / UDM.  2G mapping: Um, Abis, A.",ha="center",fontsize=10); save(f,"protocol_stack")
f,a=canvas(8.6,5.6)
rows=[("Broadcast","BCCH","BCH / DL-SCH","PBCH / PDSCH"),("Paging","PCCH","PCH","PDSCH"),("Random access","(none)","RACH","PRACH"),("Dedicated control","DCCH / CCCH","DL-SCH / UL-SCH","PDSCH / PUSCH\n+PDCCH, PUCCH"),("Traffic","DTCH","DL-SCH / UL-SCH","PDSCH / PUSCH")]
for j,(x,t) in enumerate(((11,"Function"),(32,"Logical"),(55,"Transport"),(82,"Physical"))):
    box(a,x,92,t,20 if j<3 else 30,9,11)
    for i,r in enumerate(rows): box(a,x,76-i*15,r[j],20 if j<3 else 30,10,10)
for i in range(5):
    for p,q in ((21,22),(42,45),(65,67)): link(a,(p,76-i*15),(q,76-i*15))
save(f,"channel_map")
f,a=canvas(8,3.6)
a.plot([2,98],[40,40],"k",lw=2); a.add_patch(plt.Rectangle((10,32),45,30,fill=False,hatch="..")); a.text(32,66,"2.5 km cut-and-cover tunnel",ha="center")
for x in (16,27,38,49): box(a,x,54,"RRH",7,8,9)
box(a,75,80,"Outdoor cell",18,12); box(a,60,54,"Portal\nantenna",9,14,9)
a.annotate("",xy=(72,28),xytext=(52,28),arrowprops=dict(arrowstyle="<->")); a.text(62,18,"required overlap: 24 m minimum, design 120 m",ha="center")
a.text(85,45,"Bus, 120 km/h →",ha="center"); save(f,"tunnel_overlap")
arch("arch_revised","Revised design: geo-redundant core pool + local breakout + temporary cells",
 ["Roadside RRHs","Tunnel RRHs","Terminal RRHs\n(3 carriers)","20 temporary\nsmall cells"],["Fronthaul ring"]*3+["Temp. small-cell\ngateway"],
 "MME/AMF pool\nsite A (failed)  X\nsite B 300 km\n(S1-flex)\n\nAirport local\nS-GW/UPF\nbreakout\nHSS geo-copy","CPRI / IP")
