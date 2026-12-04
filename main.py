import glob,json,re
p=glob.glob('/input/*.in')[0]
c=json.load(open(p,encoding='utf8'))
w=lambda s:re.findall(r'\w+',s)
n=lambda s:[x for x in w(s) if x!='I' and x[0].isupper()]
m={x.lower() for x in w(c['message']) if len(x)>2}
r=[]
for h in c['history']:
 if h.startswith('user: '):
  s=h[6:]
  if any(len(x)>2 and x.lower() in m for x in w(s)):r+=n(s)
r=list(dict.fromkeys(r))
d={'happy':'yay','sad':'hug','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
q=f"{c['name']}, {d[c['mood']]}!"
if r:q+=' remember '+', '.join(r)+'.'
z=[h[11:] for h in c['history'] if h.startswith('companion: ')]
if z and [x.lower() for x in w(z[-1])]==[x.lower() for x in w(q)]:q+=' okay'
v=n(c['message'])
o=p.replace('/input/','/output/').replace('.in','.out')
json.dump({'reply':q,'remember':[' '.join(dict.fromkeys(v))] if v else []},open(o,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
