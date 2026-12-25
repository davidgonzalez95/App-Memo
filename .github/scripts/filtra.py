import json,re,sys,collections,difflib
NUM=re.compile(r'^(ein|eins|eine|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|und|zig|ssig|zwan|sech|sieb|hundert|tausend|null|komma|te|ste|drit|ach|zehn|uhr|jahr|sechz|siebz)+$')
CAN=[(r'\bdoktor\b','dr'),(r'\bprofessor\b','prof'),(r'\bcirca\b','ca'),(r'\bzentimeter\b','cm'),(r'\bsecond ?hand|\bsekund ?hand','secondhand')]
def fon(t):
    for a,b in CAN:t=re.sub(a,b,t)
    t=t.replace(' ','')
    for a,b in [('ph','f'),('th','t'),('dt','t'),('ck','k'),('sch','S'),('ch','X'),('c','k'),('v','f'),('w','f'),('y','i'),('ü','i'),('ai','ei'),('ey','ei'),('ä','e'),('ie','i'),('z','ts'),('sz','s'),('q','k'),('x','ks'),('j','i')]:t=t.replace(a,b)
    t=re.sub(r'(?<=[aeiouöäü])h','',t);t=re.sub(r'(.)\1+',r'\1',t)
    return re.sub('d$','t',t)
def trivial(a,b):
    if fon(a)==fon(b):return True
    A,B=a.replace(' ',''),b.replace(' ','')
    return bool(A and B and NUM.match(A) and NUM.match(B))
if __name__=='__main__':
    L=[json.loads(l) for l in open(sys.argv[1])];q=[]
    for x in L:
        if 'id' in x:
            d=[e for e in x['difs'] if not trivial(*e)]
            if d:q.append((x,d))
    print(len(q)); 
    c=collections.Counter(v for x,_ in q for v in x['voces'].values());print(c.most_common())
    print(collections.Counter(x['nivel'] for x,_ in q))
    big=[(x['id'],a[:60],b[:60],list(x['voces'].values())) for x,d in q for a,b in d if abs(len(a.split())-len(b.split()))>3]
    for b in big:print(b)
