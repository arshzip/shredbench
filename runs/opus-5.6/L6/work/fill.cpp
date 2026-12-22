#include "grow.hpp"
int G; struct Pl{int p,o,x,y;};
typedef map<pair<int,int>,Pl> Mp;
int DR[4]={0,1,0,-1},DC[4]={1,0,-1,0};
int R0=-99999,R1=99999,Q0=-99999,Q1=99999,BX0,BX1,BY0,BY1;double GAP=2;
struct Cand{double s;int p,o,x,y,nn;};
vector<Cand> slot(const Mp&mp,const vector<char>&used,int r,int c){
  vector<pair<int,Pl>> nb;for(int s=0;s<4;s++){auto it=mp.find({r+DR[s],c+DC[s]});if(it!=mp.end())nb.push_back({s,it->second});}
  // neighbor at direction s of slot. neighbor's side facing slot = (s+2)%4
  vector<Cand> out;if(nb.empty())return out;if(r<R0||r>R1||c<Q0||c>Q1)return out;
  // sort by highest LP
  sort(nb.begin(),nb.end(),[&](auto&a,auto&b){return LP[a.second.p*8+a.second.o][(a.first+2)%4]>LP[b.second.p*8+b.second.o][(b.first+2)%4];});
  for(int m=0;m<M;m++){int p=m/8,o=m%8;if(used[p])continue;if(fixo[p]>=0&&fixo[p]!=o)continue;
    auto&n0=nb[0];int s0=n0.first;const Side&a=SD[n0.second.p*8+n0.second.o][(s0+2)%4];const Side&b=SD[m][s0];
    if(abs(a.len-b.len)>3)continue;
    int base=a.st-b.st;
    for(int d=-2;d<=2;d++){int nr;if(!mt(a,b,base+d,nr))continue;if(abs(a.st+a.len-(b.st+b.len+base+d))>3)continue;
      int x,y;if(s0==0||s0==2){y=n0.second.y+base+d;x=n0.second.x+nr;}else{x=n0.second.x+base+d;y=n0.second.y+nr;}
      double sc=max(LP[n0.second.p*8+n0.second.o][(s0+2)%4],LP[m][s0])-abs(d)*.7;bool ok=true;
      for(size_t k=1;k<nb.size()&&ok;k++){auto&q=nb[k];int s=q.first;const Side&A=SD[q.second.p*8+q.second.o][(s+2)%4];const Side&B=SD[m][s];
        int sh=(s==0||s==2)?y-q.second.y:x-q.second.x;int nr2;if(!mt(A,B,sh,nr2)){ok=false;break;}
        int dd=sh-(A.st-B.st);if(abs(dd)>3||abs(A.st+A.len-(B.st+B.len+sh))>3){ok=false;break;}
        int e=(s==0||s==2)?q.second.x+nr2-x:q.second.y+nr2-y;if(e!=0){ok=false;break;}
        sc+=max(LP[q.second.p*8+q.second.o][(s+2)%4],LP[m][s])-abs(dd)*.7;}
      auto flat=[&](int sd,int want,int org){const Side&z=SD[m][sd];int bad=0;for(int t=2;t<z.len-2;t++)if(abs(z.v[t]+org-want)>0)bad++;return bad<=1;};
      if(ok&&R0>-9999){if(c==Q0)ok=flat(2,BX0,x);if(ok&&c==Q1)ok=flat(0,BX1,x);if(ok&&r==R0)ok=flat(3,BY0,y);if(ok&&r==R1)ok=flat(1,BY1,y);}
      if(ok)out.push_back({sc,p,o,x,y,(int)nb.size()});}
  }
  sort(out.begin(),out.end(),[](auto&a,auto&b){return a.s>b.s;});return out;}

double lookOne(Mp&mp,vector<char>&used,int r,int c,const Cand&q){ // place q at r,c ; evaluate continuation
  mp[{r,c}]={q.p,q.o,q.x,q.y};used[q.p]=1;double t=0;
  for(int s=0;s<4;s++){int R=r+DR[s],Q=c+DC[s];if(mp.count({R,Q})||R<R0||R>R1||Q<Q0||Q>Q1)continue;int nn=0;for(int k=0;k<4;k++)nn+=mp.count({R+DR[k],Q+DC[k]});if(nn<2)continue;
    auto v=slot(mp,used,R,Q);if(v.empty()){t-=2;continue;}double S=0;for(size_t i=0;i<v.size();i++)S+=exp(v[i].s-v[0].s)*0+0;t+=max(-1.0,v[0].s-log(7500.0));}
  mp.erase({r,c});used[q.p]=0;return t;}
void growOn(Mp&mp,double thr,double thr2,bool look){
  vector<char> used(N,0);for(auto&k:mp)used[k.second.p]=1;
  map<pair<int,int>,vector<Cand>> cache;map<pair<int,int>,pair<double,Cand>> lc;set<pair<int,int>> dirty;
  for(auto&k:mp)for(int s=0;s<4;s++){pair<int,int> q={k.first.first+DR[s],k.first.second+DC[s]};if(!mp.count(q))dirty.insert(q);}
  while(true){
    for(auto&d:dirty)if(!mp.count(d)){cache[d]=slot(mp,used,d.first,d.second);}dirty.clear();
    double bs=-1e9;pair<int,int> bp;Cand bc;
    for(auto&kv:cache){auto&v=kv.second;const Cand*f=0;double sec=log(7500.0);for(auto&c:v){if(used[c.p])continue;if(!f){f=&c;continue;}if(c.p!=f->p||c.o!=f->o){sec=max(sec,c.s);break;}}
      if(!f)continue;double conf=f->s-sec;if(conf>bs){bs=conf;bp=kv.first;bc=*f;}}
    if(bs<thr){ if(!look)break;
      bs=-1e9;
      vector<pair<int,int>> todo;for(auto&kv:cache)if(!lc.count(kv.first))todo.push_back(kv.first);
      vector<pair<double,Cand>> rs(todo.size());
      #pragma omp parallel for schedule(dynamic)
      for(size_t i=0;i<todo.size();i++){auto pr=todo[i];Mp m2=mp;vector<char> u2=used;double b1=-1e9,b2=-1e9;Cand bb{};int cnt=0;
        for(auto&c:cache[pr]){if(u2[c.p])continue;if(++cnt>400)break;double t=c.s+lookOne(m2,u2,pr.first,pr.second,c);if(t>b1){if(!(c.p==bb.p&&c.o==bb.o))b2=b1;b1=t;bb=c;}else if(t>b2&&!(c.p==bb.p&&c.o==bb.o))b2=t;}
        rs[i]={cnt?b1-max(b2,log(7500.0)):-1e9,bb};}
      for(size_t i=0;i<todo.size();i++)lc[todo[i]]=rs[i];
      for(auto&kv:lc)if(kv.second.first>bs&&!used[kv.second.second.p]){bs=kv.second.first;bp=kv.first;bc=kv.second.second;}
      if(bs<thr2)break;}
    mp[bp]={bc.p,bc.o,bc.x,bc.y};used[bc.p]=1;cache.erase(bp);for(int s=0;s<4;s++)dirty.insert({bp.first+DR[s],bp.second+DC[s]});
    for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++)lc.erase({bp.first+i,bp.second+j});
    for(auto it=lc.begin();it!=lc.end();)if(it->second.second.p==bc.p)it=lc.erase(it);else ++it;
  }}
Mp grow(int p,int o,double thr,double thr2,bool look){Mp mp;mp[{0,0}]={p,o,0,0};growOn(mp,thr,thr2,look);return mp;}
int main(int argc,char**argv){init();priors();FILE*f=fopen(argv[1],"r");int n;if(!fscanf(f,"%d",&n))return 1;Mp mp;int r0=99,r1=-99,q0=99,q1=-99;
 int lastr=atoi(argv[5]);for(int i=0;i<n;i++){int r,c;Pl p;if(fscanf(f,"%d %d %d %d %d %d",&r,&c,&p.p,&p.o,&p.x,&p.y)!=6)return 1;mp[{r,c}]=p;r0=min(r0,r);}
 for(auto it=mp.begin();it!=mp.end();)if(it->first.first-r0>lastr)it=mp.erase(it);else{q0=min(q0,it->first.second);q1=max(q1,it->first.second);++it;}
 r1=r0+lastr;
 auto mode=[&](int sd,int r,int c)->int{map<int,int> h;for(auto&k:mp)if((r==999||k.first.first==r)&&(c==999||k.first.second==c)){const Side&z=SD[k.second.p*8+k.second.o][sd];for(int t=2;t<z.len-2;t++)h[z.v[t]+((sd%2)?k.second.y:k.second.x)]++;}int b=0,bk=0,tot=0;for(auto&k:h){tot+=k.second;if(k.second>b)b=k.second,bk=k.first;}printf("side %d mode %d: %d/%d\n",sd,bk,b,tot);return bk;};
 BX0=mode(2,999,q0);BX1=mode(0,999,q1);BY0=mode(3,r0,999);BY1=mode(1,r1,999);R0=r0;R1=r1;Q0=q0;Q1=q1;printf("grid %d..%d %d..%d\n",R0,R1,Q0,Q1);
 for(auto it=mp.begin();it!=mp.end();){auto&k=*it;const Side*z=SD[k.second.p*8+k.second.o];auto bad=[&](int sd,int w,int org){int b=0;for(int t=2;t<z[sd].len-2;t++)b+=z[sd].v[t]+org!=w;return b>1;};
   bool B=(k.first.second==Q0&&bad(2,BX0,k.second.x))||(k.first.second==Q1&&bad(0,BX1,k.second.x))||(k.first.first==R0&&bad(3,BY0,k.second.y))||(k.first.first==R1&&bad(1,BY1,k.second.y));
   if(B){printf("border-bad piece %d at %d,%d\n",k.second.p,k.first.first,k.first.second);it=mp.erase(it);}else ++it;}
 double t1=atof(argv[3]),t2=atof(argv[4]);growOn(mp,t1,t2,true);
 printf("size %zu of %d\n",mp.size(),(R1-R0+1)*(Q1-Q0+1));
 FILE*o=fopen(argv[2],"w");fprintf(o,"%zu\n",mp.size());for(auto&k:mp)fprintf(o,"%d %d %d %d %d %d\n",k.first.first,k.first.second,k.second.p,k.second.o,k.second.x,k.second.y);
 vector<char> used(N,0);for(auto&k:mp)used[k.second.p]=1;
 for(int r=R0;r<=R1;r++)for(int c=Q0;c<=Q1;c++)if(!mp.count({r,c})){auto v=slot(mp,used,r,c);if(v.empty()){int nn=0;for(int s=0;s<4;s++)nn+=mp.count({r+DR[s],c+DC[s]});if(nn>=1)printf("(%d,%d) none nn%d\n",r,c,nn);continue;}printf("(%d,%d) n=%zu:",r,c,v.size());for(size_t i=0;i<min<size_t>(4,v.size());i++)printf(" [%d/%d %.1f nn%d]",v[i].p,v[i].o,v[i].s,v[i].nn);puts("");}
}