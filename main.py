import os,json
f=os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0]
a=[(x,y)for x,y in zip(*json.load(open(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'+f)).values())if y>.2]
n=len(a)//4
e=None
s=[sorted(y for x,y in a[i*n:i*n+n])[n//2]for i in range(4)]
p=max(s)
if a[0][0]+14>a[-1][0]:j='insufficient_data'
elif p<s[0]*1.1:j='no_change'
else:
 j='spike_recovery'if s[-1]<p*.8 else'sustained_rise'if s[-1]>s[-2]*1.2 else'step_stable'
 i=s.index(p)*n+n//2
 while i and a[i][1]>s[0]*(p/s[0])**.1:i-=1
 e=a[i][0]
json.dump({'onset_time':e,'label':j},open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-3]+'.out','w'))
