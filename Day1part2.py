from pathlib import Path

chemin = Path(__file__).parent / "Day1.txt"

with open(chemin) as f:
    lignes = f.read().strip().split("\n")

nombres = [int(ligne) for ligne in lignes]

print(len(nombres))


l=[]

def add(l,i):
    a=True
    n=0
    while n<len(l) and a:
        if l[n][0]==i:
            l[n][1]+=1
            a=False
        n+=1
    if a == True:
        l.append([i,1])

i=0
while i<len(nombres):
    add(l,nombres[i])
    i+=1

a,b,c=0,0,0
a1,b1,c1=1000,1000,1000
i=0
while i<len(l):
    d=False
    if l[i][1]<a1 and not d:
        e=b
        b=a
        c=e
        a=l[i][0]
        e1=b1
        b1=a1
        c1=e1
        a1=l[i][1]
        d=True
    elif l[i][1]<b1 and not d:
        c=b
        b=l[i][0]
        c1=b1
        b1=l[i][1]
        d=True
    elif l[i][1]<c1 and not d:
        c=l[i][0]
        c1=l[i][1]
    i+=1
print(a,b,c)
z=a*b*c
print(z)