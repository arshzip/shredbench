#include "grow.hpp"
int G; struct Pl{int p,o,x,y;};
typedef map<pair<int,int>,Pl> Mp;
int DR[4]={0,1,0,-1},DC[4]={1,0,-1,0};
struct Cand{double s;int p,o,x,y,nn;};
vector<Cand> slot(const Mp&mp,const vector<char>&used,int r,int c){
  vector<pair<int,Pl>> nb;for(int s=0;s<4;s++){auto it=mp.find({r+DR[s],c+DC[s]});if(it!=mp.end())nb.push_back({s,it->second});}
  // neighbor at direction s of slot. neighbor's side facing slot = (s+2)%4
  vector<Cand> out;if(nb.empty())return out;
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
      if(ok)out.push_back({sc,p,o,x,y,(int)nb.size()});}
  }
  sort(out.begin(),out.end(),[](auto&a,auto&b){return a.s>b.s;});return out;}

double lookOne(Mp&mp,vector<char>&used,int r,int c,const Cand&q){ // place q at r,c ; evaluate continuation
  mp[{r,c}]={q.p,q.o,q.x,q.y};used[q.p]=1;double t=0;
  for(int s=0;s<4;s++){int R=r+DR[s],Q=c+DC[s];if(mp.count({R,Q}))continue;int nn=0;for(int k=0;k<4;k++)nn+=mp.count({R+DR[k],Q+DC[k]});if(nn<2)continue;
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
int main(int argc,char**argv){double thr=atof(argv[1]),thr2=atof(argv[2]);bool look=atoi(argv[3]);init();priors();
  vector<int> seeds;for(int i=0;i<N;i++)if(fixo[i]>=0)seeds.push_back(i);
  vector<char> cov(N,0);
  FILE*f=fopen("clusters.txt","w");
  for(int i:seeds){if(cov[i])continue;Mp mp=grow(i,fixo[i],thr,thr2,look);for(auto&k:mp)cov[k.second.p]=1;
    if(mp.size()>=4){int fx=0,a=99,b=-99,c=99,d=-99;for(auto&k:mp){fx+=fixo[k.second.p]>=0;a=min(a,k.first.first);b=max(b,k.first.first);c=min(c,k.first.second);d=max(d,k.first.second);}
     printf("seed %d size %zu fixed %d rows %d cols %d\n",i,mp.size(),fx,b-a+1,d-c+1);fflush(stdout);
     fprintf(f,"%zu\n",mp.size());for(auto&k:mp)fprintf(f,"%d %d %d %d %d %d\n",k.first.first,k.first.second,k.second.p,k.second.o,k.second.x,k.second.y);fflush(f);}
  }}
