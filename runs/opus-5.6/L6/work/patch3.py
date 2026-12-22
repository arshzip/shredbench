s=open('grow2.cpp').read()
s=s.replace('struct Cand{','int R0=-99999,R1=99999,Q0=-99999,Q1=99999,BX0,BX1,BY0,BY1;double GAP=2;\nstruct Cand{')
s=s.replace('vector<Cand> out;if(nb.empty())return out;','vector<Cand> out;if(nb.empty())return out;if(r<R0||r>R1||c<Q0||c>Q1)return out;')
s=s.replace('if(ok)out.push_back','''auto flat=[&](int sd,int want,int org){const Side&z=SD[m][sd];int bad=0;for(int t=2;t<z.len-2;t++)if(abs(z.v[t]+org-want)>0)bad++;return bad<=1;};
      if(ok&&R0>-9999){if(c==Q0)ok=flat(2,BX0,x);if(ok&&c==Q1)ok=flat(0,BX1,x);if(ok&&r==R0)ok=flat(3,BY0,y);if(ok&&r==R1)ok=flat(1,BY1,y);}
      if(ok)out.push_back''')
s=s.replace('if(mp.count({R,Q}))continue;int nn','if(mp.count({R,Q})||R<R0||R>R1||Q<Q0||Q>Q1)continue;int nn')
i=s.index('int main(')
s=s[:i]+'''int main(int argc,char**argv){init();priors();FILE*f=fopen(argv[1],"r");int n;if(!fscanf(f,"%d",&n))return 1;Mp mp;int r0=99,r1=-99,q0=99,q1=-99;
 int lastr=atoi(argv[5]);for(int i=0;i<n;i++){int r,c;Pl p;if(fscanf(f,"%d %d %d %d %d %d",&r,&c,&p.p,&p.o,&p.x,&p.y)!=6)return 1;mp[{r,c}]=p;r0=min(r0,r);}
 for(auto it=mp.begin();it!=mp.end();)if(it->first.first-r0>lastr)it=mp.erase(it);else{q0=min(q0,it->first.second);q1=max(q1,it->first.second);++it;}
 r1=r0+lastr;
 auto mode=[&](int sd,int r,int c)->int{map<int,int> h;for(auto&k:mp)if((r==999||k.first.first==r)&&(c==999||k.first.second==c)){const Side&z=SD[k.second.p*8+k.second.o][sd];for(int t=2;t<z.len-2;t++)h[z.v[t]+((sd%2)?k.second.y:k.second.x)]++;}int b=0,bk=0,tot=0;for(auto&k:h){tot+=k.second;if(k.second>b)b=k.second,bk=k.first;}printf("side %d mode %d: %d/%d\\n",sd,bk,b,tot);return bk;};
 BX0=mode(2,999,q0);BX1=mode(0,999,q1);BY0=mode(3,r0,999);BY1=mode(1,r1,999);R0=r0;R1=r1;Q0=q0;Q1=q1;printf("grid %d..%d %d..%d\\n",R0,R1,Q0,Q1);
 for(auto it=mp.begin();it!=mp.end();){auto&k=*it;const Side*z=SD[k.second.p*8+k.second.o];auto bad=[&](int sd,int w,int org){int b=0;for(int t=2;t<z[sd].len-2;t++)b+=z[sd].v[t]+org!=w;return b>1;};
   bool B=(k.first.second==Q0&&bad(2,BX0,k.second.x))||(k.first.second==Q1&&bad(0,BX1,k.second.x))||(k.first.first==R0&&bad(3,BY0,k.second.y))||(k.first.first==R1&&bad(1,BY1,k.second.y));
   if(B){printf("border-bad piece %d at %d,%d\\n",k.second.p,k.first.first,k.first.second);it=mp.erase(it);}else ++it;}
 double t1=atof(argv[3]),t2=atof(argv[4]);growOn(mp,t1,t2,true);
 printf("size %zu of %d\\n",mp.size(),(R1-R0+1)*(Q1-Q0+1));
 FILE*o=fopen(argv[2],"w");fprintf(o,"%zu\\n",mp.size());for(auto&k:mp)fprintf(o,"%d %d %d %d %d %d\\n",k.first.first,k.first.second,k.second.p,k.second.o,k.second.x,k.second.y);
 vector<char> used(N,0);for(auto&k:mp)used[k.second.p]=1;
 for(int r=R0;r<=R1;r++)for(int c=Q0;c<=Q1;c++)if(!mp.count({r,c})){auto v=slot(mp,used,r,c);if(v.empty()){int nn=0;for(int s=0;s<4;s++)nn+=mp.count({r+DR[s],c+DC[s]});if(nn>=1)printf("(%d,%d) none nn%d\\n",r,c,nn);continue;}printf("(%d,%d) n=%zu:",r,c,v.size());for(size_t i=0;i<min<size_t>(4,v.size());i++)printf(" [%d/%d %.1f nn%d]",v[i].p,v[i].o,v[i].s,v[i].nn);puts("");}
}'''
open('fill.cpp','w').write(s)
