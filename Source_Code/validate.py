from pathlib import Path
import pandas as pd
import numpy as np
root=Path(__file__).resolve().parent.parent
p=root/'Implementation_Results/processed.csv'
a=pd.read_csv(p)
checks=[]
def check(name, mask):
    mask=pd.Series(mask).fillna(False)
    checks.append((name,len(mask),int(mask.sum()),'PASS' if mask.all() else 'REVIEW'))
if 'COHER' in a:
    check('Latitude in [-90,90]',a.LAT.between(-90,90))
    check('Longitude in [-180,180]',a.LON.between(-180,180))
    check('Coherence in [0,1]',a.COHER.between(0,1))
    check('Finite displacement',np.isfinite(a['CUMUL.DISP.']))
    check('Unique record ID',~a.ID.duplicated(keep=False))
elif 'ping_loss' in a:
    check('Nonnegative recorded loss',a.ping_loss>=0)
    check('Finite nonnegative RTT',np.isfinite(a.ping_rttavg)&(a.ping_rttavg>=0))
    check('Finite nonnegative RTT deviation',np.isfinite(a.ping_rttmdev)&(a.ping_rttmdev>=0))
    check('Parseable timestamps',pd.to_datetime(a.timestamp,errors='coerce').notna())
else:
    check('Positive finite pressure',np.isfinite(a.pressure_hPa)&(a.pressure_hPa>0))
    check('Finite temperature',np.isfinite(a.temperature_C))
    h=a.relative_humidity_pct.dropna()
    if len(h): check('Reported humidity in [0,100]',h.between(0,100))
    check('Parseable observation dates',pd.to_datetime(a.date,errors='coerce').notna())
    print('Humidity present:',len(h),'of',len(a))
    print('Height present:',a.geopotential_height_m.notna().sum(),'of',len(a))
r=pd.DataFrame(checks,columns=['Check','Records tested','Records passing','Status'])
r.to_csv(root/'Implementation_Results/validation_checks.csv',index=False)
print(r.to_string(index=False))
