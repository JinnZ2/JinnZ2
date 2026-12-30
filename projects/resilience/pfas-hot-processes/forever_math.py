#!/usr/bin/env python3
"""forever_math.py  (stdlib only, runs offline, about a second)
Arithmetic behind README.md. Paper study. Not a recipe: it says
nothing about how to burn anything.
Tags: OBSERVED = read in a source; DERIVED = computed here from OBSERVED;
PROPOSED = assumption or idea, not tested; VOID = nobody measured it / not found.
"""
from math import exp, log, log10
import os
R = 8.314462618e-3            # kJ/mol/K
C = lambda c: c + 273.15
M = dict(F=18.998, HF=20.006, CaF2=78.075, CF4=88.003, AlF3=83.977)

# ---------- 1. thermochemistry: NIST WebBook Shomate rows (OBSERVED) ----------
S = {
'CF4': [(1000,(15.96778,210.3318,-189.4657,62.20227,-0.217317,-946.4877,224.6766)),
        (6000,(106.2221,1.076122,-0.223192,0.015753,-8.340679,-987.7755,355.9764))],
'CaO': [(3200,(49.95403,4.887916,-0.352056,0.046187,-0.825097,-652.9718,92.56096))],
'CaF2':[(1424,(89.88404,-46.12023,65.27793,-17.86271,-1.139438,-1255.008,182.0057)),
        (1800,(108.0564,10.39532,0.022966,-0.002862,-0.028030,-1288.191,147.7006))],
'HF':  [(1000,(30.11693,-3.246612,2.868116,0.457914,-0.024861,-281.4912,210.9226)),
        (6000,(24.57033,6.893391,-1.243874,0.082583,-0.234060,-279.7653,202.8525))],
'H2O': [(1700,(30.09200,6.832514,6.793435,-2.534480,0.082139,-250.8810,223.3967)),
        (6000,(41.96426,8.622053,-1.499780,0.098119,-11.15764,-272.1797,219.7809))],
'CO2': [(1200,(24.99735,55.18696,-33.69137,7.948387,-0.136638,-403.6075,228.2431)),
        (6000,(58.16639,2.720074,-0.492289,0.038844,-6.447293,-425.9186,263.6125))],
'O2':  [(700,(31.32234,-20.23531,57.86644,-36.50624,-0.007374,-8.903471,246.7945)),
        (2000,(30.03235,8.772972,-3.988133,0.788313,-0.741599,-11.32468,236.1663))],
'F2':  [(6000,(31.44510,8.413831,-2.778850,0.218104,-0.211175,-10.43260,237.2770))],
}
def HS(sp, T):
    for hi, p in S[sp]:
        if T <= hi: break
    a,b,c,d,e,f,g = p; t = T/1000
    return (a*t+b*t*t/2+c*t**3/3+d*t**4/4-e/t+f,
            a*log(t)+b*t+c*t*t/2+d*t**3/3-e/(2*t*t)+g)
def dG(rx, T):
    h = sum(n*HS(s,T)[0] for s,n in rx.items()); s = sum(n*HS(x,T)[1] for x,n in rx.items())
    return h - T*s/1000
RX = {
 'CF4 + 2 H2O -> CO2 + 4 HF   (water as partner)': dict(CF4=-1,H2O=-2,CO2=1,HF=4),
 'CF4 + 2 CaO -> CO2 + 2 CaF2 (lime as partner)' : dict(CF4=-1,CaO=-2,CO2=1,CaF2=2),
 'CF4 + O2    -> CO2 + 2 F2   (air alone)'       : dict(CF4=-1,O2=-1,CO2=1,F2=2),
 '2 HF + CaO  -> CaF2 + H2O   (the catch)'       : dict(HF=-2,CaO=-1,CaF2=1,H2O=1),
}
# ---------- 2. rates ----------
# PFOS: OBSERVED fit 400-615 C (Weber 2021). C2F6, CF4: barrier = bond energy
# (Krug 2022), prefactor fitted to Tsang's 99.99% in 1 s temperature (DERIVED).
def fitA(E, Tc): return -log(1e-4)/exp(-E/(R*C(Tc)))
K = {'PFOS (first break)': (1.3e14, 253.0),
     'C2F6': (fitA(408.0,961), 408.0), 'CF4': (fitA(552.0,1440), 552.0)}
k = lambda sp,Tc: K[sp][0]*exp(-K[sp][1]/(R*C(Tc)))
Tneed = lambda sp,frac,sec: K[sp][1]/(R*log(K[sp][0]*sec/-log(frac)))-273.15
left = lambda sp,Tc,sec: exp(-min(700,k(sp,Tc)*sec))
# Laws measured or modelled by others, NOT used in the fits above. They are what the fits are held against.
# C2F6: shock tube, 1027 to 1327 C, k = 4.3e17 exp(-(94400 +/- 4000 cal)/RT) (OBSERVED, S32).
# de = shift of the barrier in cal/mol, turned about the middle of the measured range (1450 K).
def kC2F6m(Tc, de=0):
    T=C(Tc); return 4.3e17*exp(-94400/(1.987204*T))*exp(-de/1.987204*(1/T-1/1450))
# CF4 in argon: high-pressure limit and 1 bar, from the published fits (OBSERVED, S33); CF4 slows down at low pressure.
kCF4inf = lambda T: 4.0e16*(T/2500)**-1.4*exp(-66500/T)
def kCF4bar(Tc):
    T=C(Tc); M=1e5/(8.314462618*T)*1e-6                      # mol/cm3 at 1 bar
    x=7.8e20*(T/2500)**-9.6*exp(-70000/T)*M/kCF4inf(T)
    Fc=exp(-T/155)+exp(-T/600)+exp(-4880/T); N=.75-1.27*log10(Fc)
    return kCF4inf(T)*x/(1+x)*10**(log10(Fc)/(1+(log10(x)/N)**2))
def Tfor(kf, need):                                          # C at which kf reaches need, per second
    lo,hi=700.,3000.
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=(m,hi) if kf(m)<need else (lo,m)
    return lo
def dur(s):
    for u,n in ((31557600,'yr'),(86400,'d'),(3600,'h'),(1,'s'),(1e-3,'ms')):
        if s >= u: return f'{s/u:.3g} {n}'
    return f'{s*1e6:.2g} us'

def main():
    ok = []; page = []
    def chk(name, cond): ok.append((name, bool(cond)))
    # quote(): a figure the page prints. FAILs if the arithmetic drifts from it, or if the page no longer says it.
    def quote(name, val, stated, tol, text):
        chk(f'page figure: {name} = {stated:g}', abs(val-stated)<=tol*abs(stated)); page.append((name,text))
    print('1. WHICH WAY IS DOWN  dG, kJ per mol of reaction as written')
    Ts = (25,400,900,1100,1450)
    print(f"{'':50s}"+''.join(f'{t:>8}C' for t in Ts))
    for n,rx in RX.items(): print(f'{n:50s}'+''.join(f'{dG(rx,C(t)):9.0f}' for t in Ts))
    print('  (CaF2 melts at 1418 C; the 1450 C lime figures treat it as solid: rough)')
    for sp,h in (('CF4',-933.2),('CaF2',-1225.91),('CaO',-635.09),('HF',-272.55),('CO2',-393.52),('O2',0),('F2',0)):
        chk(f'H298 {sp}', abs(HS(sp,298.15)[0]-h)<0.6)
    for sp,T in (('CF4',1000),('HF',1000),('CO2',1200),('H2O',1700),('O2',700)):
        chk(f'join {sp} at {T} K', abs(HS(sp,T)[0]-HS(sp,T+.01)[0])<0.6)
    chk('air alone is uphill, water and lime downhill at every T listed',
        all(dG(RX[n],C(t))*(-1 if 'air' in n else 1)<0 for n in RX for t in Ts))

    print('\n2. HOW LONG  half-life of the first break')
    Tk=(25,400,600,850,1000,1100,1250,1450)
    print(f"{'':20s}"+''.join(f'{t:>11}C' for t in Tk))
    for sp in K: print(f'{sp:20s}'+''.join(f'{dur(log(2)/k(sp,t)):>12}' for t in Tk))
    print('  25 C column = rate law run far outside its measured range: a size, not a prediction.')
    print('\n   temperature for 99.99% gone (of that molecule fed), held evenly')
    print(f"{'':20s}"+''.join(f'{s:>8} s' for s in (.5,1,2,5,10)))
    for sp in K: print(f'{sp:20s}'+''.join(f'{Tneed(sp,1e-4,s):8.0f} C' for s in (.5,1,2,5,10)))
    a,b=Tneed('C2F6',1e-2,2),Tneed('CF4',1e-2,2)
    print(f'   check against points not used in the fit (99% in 2 s): C2F6 {a:.0f} C vs 930 published; CF4 {b:.0f} C vs 1380')
    chk('held-out C2F6 point within 25 C',abs(a-930)<25); chk('held-out CF4 point within 25 C',abs(b-1380)<25)
    print('   that check is weak: it sits 30 C from the fitted point, so it passes for any C2F6 barrier from 300 to 500 kJ/mol')
    print('\n   the fits against rate laws they did not use, fit / law')
    rr=[k('C2F6',t)/kC2F6m(t) for t in (900,1027,1177,1327)]
    print('   C2F6, shock tube (S32), at 900, 1027, 1177, 1327 C: '+', '.join(f'{x:.2f}' for x in rr))
    chk('C2F6 fit within a factor of 2 of the shock-tube rate, 1027 to 1327 C',all(.5<x<2 for x in rr[1:]))
    chk('CF4 law copied right: 195, 1.12e5, 7.44e6 per s at 2000, 2500, 3000 K',
        all(abs(kCF4inf(T)/v-1)<.05 for T,v in ((2000,195),(2500,1.12e5),(3000,7.44e6))))
    c1,c2,c3=Tfor(lambda t:kCF4inf(C(t)),log(1e4)),Tfor(kCF4bar,log(1e4)),k('CF4',1440)/kCF4bar(1440)
    print(f'   CF4, 99.99% in 1 s, heat alone: 1440 C (S3, fitted here), {c1:.0f} C (S33, high-pressure limit), {c2:.0f} C (S33, 1 bar)')
    print(f'   CF4 CONFLICT, unresolved: at 1440 C the fit is {c3:.0f} times faster than S33 at 1 bar. Both are shown from here on.')
    quote('CF4 C for 99.99% in 1 s, 1 bar',c2,1790,.005,'1,790')
    quote('CF4 fit over S33 at 1440 C',c3,270,.03,'~270 times')
    print(f"   {'CF4 at 1 bar (S33)':20s}"+''.join(f'{dur(log(2)/kCF4bar(t)):>12}' for t in (850,1000,1100,1250,1450))+'   half-life at 850, 1000, 1100, 1250, 1450 C')
    for t,v,x in ((600,12*86400,'12 d'),(850,3.83,'4 s')): quote(f'C2F6 half-life at {t} C, s',log(2)/k('C2F6',t),v,.05,x)
    quote('PFOS half-life at 600 C, s',log(2)/k('PFOS (first break)',600),7.3,.05,'7 s')
    quote('CF4 fit half-life at 1100 C, min',log(2)/k('CF4',1100)/60,18.4,.02,'18 min')
    quote('CF4 1 bar half-life at 1100 C, d',log(2)/kCF4bar(1100)/86400,1.07,.03,'1 d')
    print('\n   percent of the molecule fed that is left, by gas path')
    for nm,T,s in (('sludge burner 850 C 2 s',850,2),('precalciner 900 C 5 s',900,5),('waste-burner rule 1100 C 2 s',1100,2),
                   ('slag furnace 1300 C 2 s',1300,2),('cement gas floor 1200 C 8 s',1200,8),('cement flame core 1800 C 1 s',1800,1)):
        print(f'   {nm:32s}'+''.join(f'  {sp.split()[0]} {(lambda v: '    <1e-9' if v<1e-9 else f'{v:9.3g}')(100*left(sp,T,s))}' for sp in K))
    print('   CF4 by S33 at 1 bar:  '+'  '.join(f'{t} C {s} s {100*exp(-min(700,kCF4bar(t)*s)):.3g}' for t,s in ((1100,2),(1300,2),(1200,8),(1800,1))))
    lm=[100*exp(-5*kC2F6m(900,d)) for d in (-4000,0,4000)]
    print(f'   C2F6 at 900 C, 5 s by the shock-tube law: {lm[1]:.2g} % left, {lm[0]:.1g} to {lm[2]:.1f} % across its own error band')
    chk('fitted C2F6 left at 900 C, 5 s lies inside the shock-tube band',lm[0]<100*left('C2F6',900,5)<lm[2])
    quote('C2F6 left at 900 C 5 s, % best',100*left('C2F6',900,5),.3,.1,'~0.3%')
    quote('C2F6 left at 900 C 5 s, % high',lm[2],1.8,.03,'0.04 to 1.8%'); quote('C2F6 left at 900 C 5 s, % low',lm[0],.043,.03,'0.04 to 1.8%')
    print('   Heat alone, evenly held. Cold lanes make real furnaces need more; flame H and OH help some.')

    print('\n3. THE CATCH  HF left over lime at equilibrium, 10% steam, 1 bar (pure solids: shows the slope, not a plant value)')
    pp=[]
    for t in (400,600,900,1100,1300,1400):
        Keq=exp(-dG(RX['2 HF + CaO  -> CaF2 + H2O   (the catch)'],C(t))/(R*C(t)))
        p=(0.10/Keq)**.5; pp.append(p); print(f'   {t:5d} C   {p*1e6:12.3g} ppm HF')
    chk('catch weakens as it gets hotter',pp==sorted(pp))

    print('\n4. GLADSTONE KILN 2, 2017: could that trial have seen the fluorine?')
    fl=28.55/60*(1-.9999993)                 # g/s PFOS out at reported DRE
    foam_t,flow,f3,f20=1.0,480000.,.003,.02                  # t/h; m3/h (flow DERIVED from the report's emission rate / concentration)
    clk=200.; Fin=foam_t*1000*f3           # kg/h at 0.3% F
    print(f'   fluorine in with foam            {Fin:6.1f} kg/h   (0.3% F of about 1 t/h foam)')
    print(f'   adds to clinker if all caught    {Fin*1e6/(clk*1000):6.1f} mg/kg, on a background of 730 to 1400')
    print(f'   stack reading if NONE is caught  {Fin*1e6*M["HF"]/M["F"]/flow:6.1f} mg/m3 HF, permit limit 50')
    print(f'   stack reading of 0.05 mg/m3 F  = {100*.05e-6*flow/Fin:6.2f} % of foam fluorine')
    rise=(.045-.031)*1e-6*flow*M['F']/M['HF']; day2=.807*1000*.003
    print(f'   the report\'s 0.045 against 0.031 mg/m3, if foam was on = {100*rise/day2:4.2f} % of foam fluorine out as HF (its text says foam was off)')
    F2=foam_t*1000*f20; none=lambda F:F*1e6*M['HF']/M['F']/flow
    print(f'   same at 2% F: {F2:.0f} kg/h in, +{F2*1e6/(clk*1000):.0f} mg/kg, {none(F2):.1f} mg/m3 if none is caught, 0.05 mg/m3 = {100*.05e-6*flow/F2:.2f} %')
    fx=50/none(1)/(foam_t*1000)*100
    print(f'   the 50 mg/m3 limit stays blind to a total loss up to {fx:.1f} % F at 1 t/h')
    chk('fluorine count closes: stack HF if none is caught, turned back into kg/h, is what went in',abs(none(Fin)*flow*M['F']/M['HF']/1e6-Fin)<1e-9)
    for n,v,st,tol,x in (('foam F in, kg/h',Fin,3,.01,'3 kg/h'),('foam F in at 2%, kg/h',F2,20,.01,'20 kg/h'),
        ('clinker gain, mg/kg',Fin*1e6/(clk*1000),15,.01,'~15 mg/kg'),('clinker gain at 2%, mg/kg',F2*1e6/(clk*1000),100,.01,'~100 mg/kg'),
        ('stack if none caught, mg/m3',none(Fin),6.6,.01,'6.6 mg/m³'),('stack if none caught at 2%, mg/m3',none(F2),44,.01,'44 mg/m³'),
        ('0.05 mg/m3 as % of foam F',100*.05e-6*flow/Fin,.8,.01,'0.8%'),('limit blind up to % F',fx,2.3,.02,'2.3% F'),
        ('trial rise as % of foam F',100*rise/day2,.26,.03,'~0.3% of the foam')): quote(n,v,st,tol,x)
    cf4=Fin*.01*M['CF4']/(4*M['F'])*1e9/flow
    print(f'   1% of foam fluorine leaving as CF4 = {cf4:4.0f} ug/m3; methods report CF4 down to about 3 to 6')
    print(f'   so the gas side can see about    {5/cf4:6.2f} % of foam fluorine as CF4; the clinker side cannot see any')
    rows=[(5241.1,56.9,1230),(5231.5,58.1,1260),(5337.1,51.3,1000),(4644.9,38.2,1020),(5405.1,32.2,730),
          (5353.3,41.9,1070),(5296.8,54.0,880),(5015.6,44.0,740),(5525.9,72.,1260),(5308.2,48.,1400)]
    q=[c*f*1e-6/(a*.13) for c,a,f in rows]
    quote('5 ug/m3 CF4 as % of foam F',5/cf4,.07,.03,'~0.07% of the foam')
    print('   potlining ash days, clinker F out / ash F in (raw-meal F not counted, so this runs high):')
    print('   '+' '.join(f'{100*x:.0f}%' for x in q)+f'   sum {100*sum(c*f*1e-6 for c,a,f in rows)/sum(a*.13 for c,a,f in rows):.0f}%')
    quote('potlining days, F out / ash F in, %',100*sum(c*f*1e-6 for c,a,f in rows)/sum(a*.13 for c,a,f in rows),86,.01,'86% summed')
    quote('ash F low, kg/h',min(a for c,a,f in rows)*130/24,174,.01,'174 to 390'); quote('ash F high, kg/h',max(a for c,a,f in rows)*130/24,390,.01,'174 to 390')
    print(f'   ash F fed {min(a for c,a,f in rows)*.13:.1f} to {max(a for c,a,f in rows)*.13:.1f} t/day; foam F at 1 t/h {Fin*24/1000:.2f} t/day')
    def steam(T): return (HS('H2O',C(T))[0]+285.83)/18.015   # liquid 25 C -> steam T, GJ/t
    print(f'   water heat: {steam(1450):.1f} GJ/t to 1450 C, {steam(1800):.1f} to 1800 C, {steam(350):.1f} still lost at a 350 C exit; kiln burns about 700 GJ/h')
    chk('water heat near 5 to 7 GJ/t',5<steam(1450)<7)

    print('\n5. FLUORINE BOUGHT vs FLUORINE IN THE WASTE')
    fc=2*M['F']/M['CaF2']; fa=3*M['F']/M['AlF3']
    kiln=5000*.001                           # 0.1% F in clinker
    gal=2e6*3.785/1000                       # t, density taken as 1
    print(f'   F in CaF2 {100*fc:.1f}% by mass, in AlF3 {100*fa:.1f}%, in PTFE 76.0%, in PFOS acid 64.6%')
    print(f'   one 5000 t/day kiln, +0.1% F in clinker       {kiln:7.1f} t F/day = {kiln*330:6.0f} t F/yr')
    print(f'   aluminium cells, 20 kg AlF3 per t metal       {20*fa:7.1f} kg F/t')
    print(f'   US metallurgical fluorspar imports 2025e, 20 kt {20*fc:6.1f} kt F/yr at most (if pure CaF2)')
    print(f'   world fluorspar mined 2025, 10 Mt             {10*fc:7.1f} Mt F/yr at most')
    lo,hi=gal*f3,gal*f20
    print(f'   US military foam waiting, 2 M gal = {gal:.0f} t     {lo:5.0f} t F at 0.3% F, {hi:.0f} t at 2% (0.2 to 2% = brands listed in the 2017 report)')
    print(f'      = {lo/kiln:.1f} to {hi/kiln:.0f} days of ONE kiln\'s mineralizer, but {gal/24:.0f} days of feeding at 1 t/h: water sets the pace')
    e1,e2=23.5*.59,23.5*.76
    print(f'   EU fluoropolymer waste 2020, 23.5 kt/yr       {e1:5.1f} to {e2:.1f} kt F/yr (all PVDF .. all PTFE) = {e1*1000/(kiln*330):.0f} to {e2*1000/(kiln*330):.0f} such kilns')
    print("   foam needed to carry one kiln's 0.1% F, nearly all water, against about 700 GJ/h the kiln burns")
    need=lambda f:kiln/f/24
    for f in (.002,f3,.01,f20):
        print(f'      at {100*f:.1f}% F  {need(f):6.1f} t/h  {need(f)*steam(1450):5.0f} GJ/h  {need(f)*steam(1450)/7:4.0f} % of the heat  {need(f)/foam_t:4.0f} x the feed rate tried  US stock lasts {gal*f/kiln:4.1f} days')
    chk('fluorine count closes: foam t/h x 24 x F share = 5 t F/day at both ends',all(abs(need(f)*24*f-5.0)<1e-9 for f in (f3,f20)))
    for n,v,st,tol,x in (('kiln F, t/yr',kiln*330,1650,.001,'1,650 t F/yr'),('kiln F, t/day',kiln,5,.001,'5 t F/day'),
        ('foam F, t at 0.3%',lo,23,.02,'~23 t F'),('foam F, t at 2%',hi,150,.02,'~150 t F'),
        ('foam days, low',lo/kiln,4.5,.02,'4.5 to 30 days'),('foam days, high',hi/kiln,30,.02,'4.5 to 30 days'),('water days',gal/24,315,.01,'~315 days'),
        ('foam t/h at 0.3%',need(f3),70,.02,'~70 t/h'),('foam GJ/h at 0.3%',need(f3)*steam(1450),400,.02,'~400 GJ/h'),
        ('foam t/h at 2%',need(f20),10,.05,'~10 t/h'),('foam GJ/h at 2%',need(f20)*steam(1450),59,.02,'~59 GJ/h'),
        ('EU waste F low, t/yr',e1*1000,14000,.02,'~14,000 to 18,000'),('EU waste F high, t/yr',e2*1000,18000,.02,'~14,000 to 18,000'),
        ('kilns fed low',e1*1000/(kiln*330),8.4,.01,'~8 to 11'),('kilns fed high',e2*1000/(kiln*330),10.8,.01,'~8 to 11'),
        ('US spar F, t/yr',20*fc*1000,9700,.01,'9,700 t F/yr'),('world spar F, t/yr',10*fc*1e6,4900000,.01,'4,900,000 t F/yr'),
        ('AlF3 F, kg/t metal',20*fa,13.6,.01,'13.6 kg F')): quote(n,v,st,tol,x)
    md=os.path.join(os.path.dirname(os.path.abspath(__file__)),'README.md')
    if os.path.exists(md):
        with open(md,encoding='utf-8') as fh: txt=fh.read()
        miss=[n for n,x in page if x not in txt]
        chk(f'README.md still says all {len(page)} quoted figures'+(': missing '+', '.join(miss) if miss else ''),not miss)
    else: print('\nREADME.md not beside this script: the check that the page says these figures was NOT RUN')
    print('\nCHECKS'); 
    for n,g in ok: print(('  pass  ' if g else '  FAIL  ')+n)
    print(f'  {sum(g for _,g in ok)} of {len(ok)} pass')
    return 0 if all(g for _,g in ok) else 1
if __name__=='__main__': raise SystemExit(main())
