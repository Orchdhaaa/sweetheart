import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
f=[x for x in os.listdir('/input')if x.endswith('.in')][0]
c=json.load(open('/input/'+f))
w=lambda s:re.findall(r'[^\W_]+',s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
m={x.lower()for x in w(c['message'])if len(x)>2}
r=[]
for h in c['history']:
 if h[0]=='u'and any(len(x)>2and x.lower()in m for x in w(h[6:])):
  r+=n(h[6:])
g=n(c['message'])
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':c['name']+', '+M[c['mood']]+', I remember '+(', '.join(r)if r else 'everything')+', I am here with you.','remember':[' '.join(g)]if g else[]})+'\n')
