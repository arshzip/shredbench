from tx import *
s=load('w3.pkl')
def tryall(Yb,x0,opts,f='b'):
  r=[]
  for t in opts:
    L=linefit(s,Yb,f,t,x0);r.append((round(sum(min(a[3],8) for a in L),1),t,[(a[1],a[2],a[3]) for a in L if a[3]>1.2][:5]))
  r.sort();
  for x in r[:4]:print(Yb,x)
p=["","would ","had ","to ","had a ","could ","ever ","asked ","he ","we ","will ","has ","a ","my ","her ","his ","I ","in ","us ","at ","did ","can ","by ","on ","of ","or "]
tryall(-388,48,[a+w+". The wind came from the north-west at roughly th" for a in p for w in "book took look brook shook stock ask knock desk dock back pack check task deck bunk cook hook unlock stuck luck truck clock lock drink link think thank bank work week seek pick kick sick block awake".split()])
tryall(134,78,["4. "+a+" coins, none of them local" for a in "Two Three Twelve Ten Thirteen Thirty Twenty Tarnished Tin Tiny The Two&old Two+odd Two+gold Three+old Three+gold Two+small Three+foreign Ten+silver Two+silver Three+silver Two+copper Three+copper Two+brass Twelve+silver Twelve+copper Twelve+gold Ten+copper Ten+gold Two+dozen".replace('+',' ').split() ]+["4. "+a+" coins, none of them local" for a in ["Two old","Two gold","Three old","Three gold","Three small","Three foreign","Two silver","Three silver","Two copper","Three copper","Two foreign","Twelve gold","Twelve silver","Twelve old","Ten silver"]])
