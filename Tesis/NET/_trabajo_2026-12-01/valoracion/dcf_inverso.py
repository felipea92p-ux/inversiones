"""DCF inverso de NET sobre OWNER EARNINGS (FCF de la empresa − SBC). Solo contexto: el proceso terminó en el Paso 2.
Inputs HECHO: ingresos TTM 3T26 2.732,9 M; FCF TTM 322,0 M; SBC TTM 565,4 M; precio 319,50 (IBKR 1-dic-2026, REALTIME);
acciones 379 M (diluidas guiadas 4T26, 8-K 2026-11-05) ; caja+valores 5.128,7; convertibles 4.500 de principal (10-Q 3T26 l.3547).
WACC bottom-up de mercado (candado B): rf 4,93% (UST 10a, Treasury 30-nov-2026) + beta 1,30 (Blume 60m propia, cruda 1,44) x ERP 4,20% (Damodaran 1-oct, último registrado) -> Ke 10,39%; deuda ≈4% del valor -> WACC ≈10,2%."""
import json
REV0=2732.9; OE0=322.0-565.4; P=319.50; SH=379.0; NETCASH=5128.7-4500.0
EV=P*SH-NETCASH
def value(cagr, m_term, wacc=0.102, g_inf=0.04, years=10):
    rev=REV0; m0=OE0/REV0; pv=0
    for t in range(1,years+1):
        g=cagr  # crecimiento constante (generoso: sin desvanecimiento)
        rev*=1+g; m=m0+(m_term-m0)*t/years
        pv+=rev*m/(1+wacc)**t
    tv=rev*m_term*(1+g_inf)/(wacc-g_inf)/(1+wacc)**years
    return (pv+tv+NETCASH)/SH
def solve_cagr(m_term, wacc=0.102):
    lo,hi=0.0,0.8
    for _ in range(80):
        mid=(lo+hi)/2
        lo,hi=(mid,hi) if value(mid,m_term,wacc)<P else (lo,mid)
    return mid
out={'EV_MUSD':EV,'oe_margin_ttm':OE0/REV0,'precio':P,'acciones':SH,
 'cagr_exigida':{f'{int(m*100)}%':{f'{w:.3f}':solve_cagr(m,w) for w in (0.092,0.102,0.112)} for m in (0.20,0.25,0.30,0.35)},
 'rejilla_vps':{'cagrs':[.15,.20,.25,.30,.35],'margenes':[.20,.25,.30,.35],'vps':[[value(c,m) for c in (.15,.20,.25,.30,.35)] for m in (.20,.25,.30,.35)]}}
for m,d in out['cagr_exigida'].items():
    c=d['0.102']; print(f"margen OE terminal {m}: CAGR 10a exigida {c*100:.1f}%  -> ingresos año 10 {REV0*(1+c)**10/1000:.1f} B  (WACC 9,2/10,2/11,2: "+' / '.join(f'{v*100:.1f}%' for v in d.values())+')')
print('EV',round(EV),'OE margin TTM',round(OE0/REV0*100,1))
for m,row in zip(out['rejilla_vps']['margenes'],out['rejilla_vps']['vps']): print(m,[round(v) for v in row])
json.dump(out,open('dcf_inverso.json','w'),indent=1)
