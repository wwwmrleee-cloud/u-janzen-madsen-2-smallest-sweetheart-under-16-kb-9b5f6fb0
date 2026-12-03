import json,os,re
W=re.compile(r'\w+').findall
K=lambda a:[x for x in a if x[0].isupper()]
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
for f in os.listdir(I:=os.getenv('MAKEFUN_INPUT_DIR')or'/input'):
 c=json.load(open(I+'/'+f))
 n,mo,h,s=c.values()
 m={x.lower()for x in W(s)if x[2:]}
 R=[]
 for t in h:
  if t[0]=='u':
   w=W(t[6:])
   if m&{x.lower()for x in w if x[2:]}:R+=K(w)
 N=K(W(s))
 r=' '.join([M[mo],n]+R+N+[M[mo]])
 json.dump({'reply':r,'remember':N},open(O+'/'+f[:-2]+'out','w'))
