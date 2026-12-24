"""Extra experiments for the lessons in Machine-Learning/. They are NOT part of the report.

Run from the repository root:   python Machine-Learning/extra_experiments.py      (about 5 minutes)

The script reuses the code cells of the notebook (data, split, models, selected settings),
trains the final models again and then runs the additional comparisons. Results are printed.
"""
import json, warnings
import matplotlib; matplotlib.use("Agg")
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
warnings.filterwarnings("ignore")

cells = ["".join(c["source"]) for c in json.load(open("fruit_spoilage_risk.ipynb", encoding="utf8"))["cells"]]
def cell(start): return next(c for c in cells if c.startswith(start))
display = print
exec(cell("import pandas as pd")); exec(cell("import time, copy")); exec(cell("df = raw.copy()"))
exec(cell("# 1) stratified")); exec(cell("def make_prep")); exec(cell("class MLP"))
exec(cell("N_CONFIGS = 24").split("def search")[0])
BEST_MLP, BEST_GB = mlp_space[19], gb_space[21]      # the winners of the search in Section 3.4
exec(cell("SEEDS = range(10)"))

R={};GB=lambda s=0:HistGradientBoostingClassifier(random_state=s)
acc=lambda m,X,y:float(np.mean((proba(m,X)>.5)==y))
# 1 duplicates: 1-NN on raw vs clean, same number of rows
from sklearn.neighbors import KNeighborsClassifier
o={}
for nm,D in(('raw',df),('clean',clean)):
    q={'NN':[],'GB':[],'seen':[]}
    for s in range(10):
        d=D.sample(8115,random_state=s) if nm=='raw' else D
        a,b=train_test_split(d,test_size=.2,random_state=s,stratify=d[TARGET]);(X,y),(Z,z)=prepare(a,b)
        q['NN'].append(acc(KNeighborsClassifier(1).fit(X,y),Z,z));q['GB'].append(acc(GB(s).fit(X,y),Z,z))
        q['seen'].append(float(b.merge(a.drop_duplicates(),on=FEATURES+[TARGET],how='left',indicator=True)['_merge'].eq('both').mean()))
    o[nm]={k:(np.mean(v),np.std(v,ddof=1)) for k,v in q.items()}
R['dups']=o;print('dups',o)
# coin labels dup
# 2 capacity
w=[1,2,3,4,8,16,32,64,128];cap={}
for h in w:
    v=[]
    for k,((Xt,yt),(Xv,yv)) in enumerate(fold_data):
        m=train_mlp(Xt,yt,Xv,yv,hidden=(h,),lr=3e-3,epochs=200,seed=k);v.append((m.hist['train'][-1],m.hist['val'][-1],acc(m,Xt,yt),acc(m,Xv,yv)))
    cap[h]=np.array(v)
R['cap']=cap;print('cap',{h:v.mean(0).round(4).tolist() for h,v in cap.items()})
# 3 hidden representation
m=models['MLP'][0];torch.manual_seed(0);m0=MLP(8,(64,64),0,'he')
def hid(m,X):
    x=torch.as_tensor(X)
    with torch.no_grad():
        for l in list(m.net)[:-1]:x=l(x)
    return x.numpy()
m.eval();m0.eval();i=np.random.RandomState(0).permutation(len(X_big))[:900]
def pc(H):H=H-H.mean(0);u,s,v=np.linalg.svd(H,full_matrices=False);return u[:,:2]*s[:2],(s[:2]**2/(s**2).sum())
R['hid']={'in':pc(X_big[i]),'rand':pc(hid(m0,X_big[i])),'out':pc(hid(m,X_big[i])),'y':y_big[i],'fruit':big_test.fruit.values[i]}
Hd,Hb=hid(m,X_dev),hid(m,X_big);H0d,H0b=hid(m0,X_dev),hid(m0,X_big)
R['hidacc']={'in':acc(LogisticRegression(max_iter=3000).fit(X_dev,y_dev),X_big,y_big),'rand':acc(LogisticRegression(max_iter=3000).fit(H0d,y_dev),H0b,y_big),'out':acc(LogisticRegression(max_iter=3000).fit(Hd,y_dev),Hb,y_big)};print(R['hidacc'])
# 4 shift: leave out one fruit / hot rows; many train rows
sh={}
for f in sorted(dev.fruit.unique()):
    a=dev[dev.fruit!=f];r_={}
    for n,fit in(('MLP',lambda X,y,s:fit_mlp(X,y,s,**BEST_MLP)),('Boosting',lambda X,y,s:fit_gb(X,y,s,**BEST_GB))):
        p_=make_prep().fit(dev[FEATURES]);T=lambda d:p_.transform(d[FEATURES]).astype(np.float32)
        b=big_test[big_test.fruit==f];g=big_test[big_test.fruit!=f];M=[fit(T(a),a[TARGET].to_numpy(copy=True),s) for s in range(5)]
        r_[n]=(np.mean([acc(m,T(g),g[TARGET].values) for m in M]),np.mean([acc(m,T(b),b[TARGET].values) for m in M]))
    sh[f]=(r_,max(big_test[big_test.fruit==f][TARGET].mean(),1-big_test[big_test.fruit==f][TARGET].mean()))
for t in(('cool->warm',lambda d:d.temp_c<=24),):
    a=dev[t[1](dev)];b=big_test[~t[1](big_test)];g=big_test[t[1](big_test)];r_={}
    for n,fit in(('MLP',lambda X,y,s:fit_mlp(X,y,s,**BEST_MLP)),('Boosting',lambda X,y,s:fit_gb(X,y,s,**BEST_GB))):
        p_=make_prep().fit(a[FEATURES]);T=lambda d:p_.transform(d[FEATURES]).astype(np.float32);M=[fit(T(a),a[TARGET].to_numpy(copy=True),s) for s in range(5)]
        r_[n]=(np.mean([acc(m,T(g),g[TARGET].values) for m in M]),np.mean([acc(m,T(b),b[TARGET].values) for m in M]))
    sh[t[0]]=(r_,len(a),len(b))
R['shift']=sh;print('shift',sh)
# 5 feature engineering ablations for LR and MLP, 5-fold
fe={}
def raw_num(tr,va):
    code={f:i for i,f in enumerate(sorted(dev.fruit.unique()))};g=lambda d:np.c_[d.fruit.map(code),d[FEATURES[1:]]].astype(np.float32);return [(g(d),d[TARGET].to_numpy(copy=True)) for d in(tr,va)]
def nolog(tr,va):
    P_=ColumnTransformer([('f',OneHotEncoder(sparse_output=False),['fruit']),('n',StandardScaler(),FEATURES[1:])]).fit(tr[FEATURES]);return [(P_.transform(d[FEATURES]).astype(np.float32),d[TARGET].to_numpy(copy=True)) for d in(tr,va)]
for nm,pr in(('raw numbers',raw_num),('one-hot + scaling',nolog),('+ log light',lambda a,b:prepare(a,b))):
    q={'LogReg':[],'MLP':[],'Boosting':[]}
    for k,(tr,va) in enumerate(folds):
        (Xt,yt),(Xv,yv)=pr(dev.iloc[tr],dev.iloc[va])
        q['LogReg'].append(acc(LogisticRegression(max_iter=20000).fit(Xt,yt),Xv,yv));q['MLP'].append(acc(fit_mlp(Xt,yt,k,**BEST_MLP),Xv,yv));q['Boosting'].append(acc(fit_gb(Xt,yt,k,**BEST_GB),Xv,yv))
    fe[nm]={k:(np.mean(v),np.std(v,ddof=1)) for k,v in q.items()}
R['fe']=fe;print('fe',fe)
# interactions given by hand for LR
def inter(d,p_):X=p_.transform(d[FEATURES]);return np.c_[X,np.einsum('ij,ik->ijk',X[:,:4],X[:,4:]).reshape(len(X),-1)]
p_=make_prep().fit(dev[FEATURES]);R['lr_inter']=acc(LogisticRegression(max_iter=5000).fit(inter(dev,p_),y_dev),inter(big_test,p_),y_big);print('LR+fruit interactions',R['lr_inter'],acc(models['LogReg'][0],X_big,y_big))
# 6 drop feature
dr={}
for c in FEATURES:
    keep={'fruit':[0,1,2,3],'light_lux':[4],'temp_c':[5],'humidity_pct':[6],'co2_ppm':[7]}[c];ix=[j for j in range(8) if j not in keep]
    dr[c]=(np.mean([acc(fit_gb(X_dev[:,ix],y_dev,s,**BEST_GB),X_big[:,ix],y_big) for s in range(5)]),np.mean([acc(fit_mlp(X_dev[:,ix],y_dev,s,**BEST_MLP),X_big[:,ix],y_big) for s in range(5)]))
R['drop']=dr;print('drop',dr)
# 7 split luck: single 80/20 split
sp=[]
for s in range(60):
    a,b=train_test_split(sample,test_size=.2,stratify=sample[TARGET],random_state=s);(X,y),(Z,z)=prepare(a,b);sp.append((acc(fit_gb(X,y,0,**BEST_GB),Z,z),acc(LogisticRegression(max_iter=1000).fit(X,y),Z,z)))
R['split']=np.array(sp);print('split',R['split'].min(0),R['split'].max(0),R['split'].mean(0))
# 8 unknown inputs
U=pd.DataFrame({'fruit':['Orange','Banana','Tomato','Pineapple'],'temp_c':[4,4,60,-20],'humidity_pct':[60,60,10,95],'light_lux':[500,0,12,12],'co2_ppm':[400,2000,0,5000]});Q=prep_dev.transform(U[FEATURES]).astype(np.float32) if 'prep_dev' in globals() else make_prep().fit(dev[FEATURES]).transform(U[FEATURES]).astype(np.float32)
R['unk']=(U,{n:np.array([proba(m,Q) for m in models[n]]) for n in models});print(U.assign(**{n:v.mean(0).round(3) for n,v in R['unk'][1].items()}))
# 9 error rows big_test
e={n:((P[n,'big_test']>.5)!=y_big).mean(0) for n in models};bt=big_test.copy()
for n in e:bt['err_'+n]=e[n]
R['err']=bt;print(bt.groupby('fruit')[['err_LogReg','err_MLP','err_Boosting']].agg(['mean','sum']).round(4));print('never wrong/any',{n:((e[n]>0).sum(),(e[n]==1).sum()) for n in e},'both any',((e['MLP']>0)&(e['Boosting']>0)).sum())