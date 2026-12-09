"""Modelo de costo por pasajero de bus urbano (base: modelo tarifario oficial Quito, Informe SM-DMPPM-168-2020).
Datos oficiales Quito: bus tipo urbano 194 km/dia, 63,826 km/anio, 306,241 pas/anio, 2.4 choferes + 2.4 ayudantes por bus,
precios (USD): Euro III 122,000; Euro V 143,100; Euro VI 171,720; hibrido 260,182; electrico 200,000; gas 155,000;
rendimiento km/gal: EuroIII 8.1, EuroV/VI 9.3, hibrido 12.1; electrico 1.0 (kWh/km, ver nota); vida 10 anios, salvamento 50%;
deuda 60% a 14% EA; WACC 13%; admin 188 USD/mes/bus; seguro 3%.
SUPUESTOS PROPIOS (NO VERIFICADOS): salarios, factor prestacional, mantenimiento por km, vida de bateria."""
KM=63826; PAX=306241
def anualidad(pv,r,n): return pv*r/(1-(1+r)**-n)
def costo(precio,fuel_usd_km,mant_km,wacc=0.13,ayud=2.4,chof=2.4,vida=10,salv=0.5,sal_chof=650,sal_ayud=482,fp=1.45):
    capex=anualidad(precio,wacc,vida)-anualidad(precio*salv,wacc,vida)*0 -(precio*salv)/((1+wacc)**vida)*wacc/(1-(1+wacc)**-vida)
    lab=(chof*sal_chof+ayud*sal_ayud)*fp*12
    tot=capex+fuel_usd_km*KM+mant_km*KM+lab+precio*0.03+188*12+250
    return tot, tot/PAX, dict(capex=capex,comb=fuel_usd_km*KM,mant=mant_km*KM,lab=lab)
def fuel_d(p,kmgal): return p/kmgal
print("ESCENARIO | costo anual/bus USD | USD por pasajero")
for nombre,pdiesel in [("Diesel 1.75 USD/gal (hoy)",1.75),("Diesel 2.60 (Anio 4)",2.60),("Diesel 3.25 paridad",3.25)]:
    t,pp,d=costo(143100,fuel_d(pdiesel,9.3),0.12); print(f"Euro V {nombre}: {t:,.0f} | {pp:.3f}  {({k:round(v) for k,v in d.items()})}")
print("--- Palancas sobre Euro V a paridad 3.25")
base,_,_=costo(143100,fuel_d(3.25,9.3),0.12)
def show(n,t): print(f"{n}: {t:,.0f} USD/anio | {t/PAX:.3f} USD/pas | delta {t-base:+,.0f}")
show("Base Euro V paridad",base)
show("Sin ayudantes (cobro electronico)",costo(143100,fuel_d(3.25,9.3),0.12,ayud=0)[0])
show("Ayudantes 1.2 (transicion 50%)",costo(143100,fuel_d(3.25,9.3),0.12,ayud=1.2)[0])
show("Choferes 2.0/bus (turnos 8h optimizados)",costo(143100,fuel_d(3.25,9.3),0.12,chof=2.0)[0])
show("Eco-conduccion -7% combustible",costo(143100,fuel_d(3.25,9.3)*0.93,0.12)[0])
show("Financ. multilateral/leasing WACC 9%",costo(143100,fuel_d(3.25,9.3),0.12,wacc=0.09)[0])
show("Hibrido (260,182; 12.1 km/gal; mant 0.11)",costo(260182,fuel_d(3.25,12.1),0.11)[0])
show("Gas (155,000; 3.0 km/m3 a 1.00 USD/m3)",costo(155000,1.00/3.0,0.12)[0])
for pe in (200000,300000,400000):
    show(f"Electrico {pe:,} (1.0 kWh/km a 0.082; mant 0.08; vida 10)",costo(pe,0.082,0.08)[0])
comb=costo(143100,fuel_d(3.25,9.3)*0.93,0.12,wacc=0.09,ayud=0,chof=2.0)[0]
show("COMBINADO: sin ayudantes + choferes 2.0 + eco -7% + WACC 9%",comb)
# precio electrico de equilibrio vs Euro V a paridad
lo,hi=100000,600000
for _ in range(60):
    m=(lo+hi)/2
    if costo(m,0.082,0.08)[0]>base: hi=m
    else: lo=m
print(f"Precio electrico de equilibrio vs Euro V a paridad (bateria incluida, sin reemplazo): {lo:,.0f} USD")
