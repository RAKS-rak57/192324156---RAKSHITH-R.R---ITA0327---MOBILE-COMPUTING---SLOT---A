steps=[("PRACH preamble (channel request)",5),("Random access response",5),("RRC connection request/setup (assignment)",20),
("NAS service request",15),("Authentication + security (AKA)",60),("E-RAB / default bearer setup",40),
("IMS emergency registration + SIP INVITE",250),("Gateway to PSAP, ringing",400)]
t=0
for n,ms in steps: t+=ms; print(f"  {n:45s}+{ms:4d} ms  t={t:4d} ms")
print(f"Emergency setup (estimated, unloaded): {t/1000:.2f} s")
