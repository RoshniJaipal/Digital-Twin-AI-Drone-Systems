from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import zipfile
root=Path(__file__).resolve().parent.parent
out=root/'Implementation_Results'; out.mkdir(exist_ok=True)
d=pd.read_csv(root/'Datasets/report.csv.gz',sep=';')
a=d[['timestamp','ping_loss','ping_rttavg','ping_rttmdev']].copy()
for c in a.columns[1:]: a[c]=pd.to_numeric(a[c],errors='coerce')
a=a[(a.ping_loss.between(0,100)) & (a.ping_rttavg>=0) & (a.ping_rttmdev>=0)]
a.to_csv(out/'processed.csv',index=False); a.describe().to_csv(out/'statistics.csv')
fig,ax=plt.subplots(figsize=(8,5)); ax.hist(a.ping_rttavg,bins=60); ax.set(xlabel='Mean ping RTT (source units)',ylabel='Records',title='Recorded network latency distribution'); fig.tight_layout(); fig.savefig(out/'observations.png',dpi=160); plt.close(fig)
print(f'Input rows: {len(d)}; valid selected records: {len(a)}; median RTT (source units): {a.ping_rttavg.median():.3f}; mean loss (source units): {a.ping_loss.mean():.3f}.')
