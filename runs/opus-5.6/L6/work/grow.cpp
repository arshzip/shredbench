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
Mp grow(int p,int o,double thr,int maxn=2000){
  Mp mp;vector<char> used(N,0);mp[{0,0}]={p,o,0,0};used[p]=1;
  map<pair<int,int>,vector<Cand>> cache;set<pair<int,int>> dirty;for(int s=0;s<4;s++)dirty.insert({DR[s],DC[s]});
  while((int)mp.size()<maxn){
    for(auto&d:dirty)if(!mp.count(d))cache[d]=slot(mp,used,d.first,d.second);dirty.clear();
    double bs=-1e9;pair<int,int> bp;Cand bc;vector<pair<int,int>> re;
    for(auto&kv:cache){auto&v=kv.second;size_t i=0;vector<Cand> w;for(auto&c:v){if(!used[c.p])w.push_back(c);if(w.size()>=2&&w[1].p!=w[0].p)break;}
      if(w.empty())continue;double sec=log(7500.0);for(size_t k=1;k<w.size();k++)if(w[k].p!=w[0].p||w[k].o!=w[0].o){sec=max(sec,w[k].s);break;}
      double conf=w[0].s-sec; if(conf>bs){bs=conf;bp=kv.first;bc=w[0];}}
    if(bs<thr)break;
    mp[bp]={bc.p,bc.o,bc.x,bc.y};used[bc.p]=1;cache.erase(bp);for(int s=0;s<4;s++)dirty.insert({bp.first+DR[s],bp.second+DC[s]});
  }
  return mp;}
int main(int argc,char**argv){double thr=argc>1?atof(argv[1]):3;init();priors();
  vector<int> seeds;for(int i=0;i<N;i++)if(fixo[i]>=0)seeds.push_back(i);
  vector<char> cov(N,0);
  FILE*f=fopen("clusters.txt","w");
  for(int i:seeds){if(cov[i])continue;Mp mp=grow(i,fixo[i],thr);for(auto&k:mp)cov[k.second.p]=1;
    if(mp.size()>=4){int fx=0,a=99,b=-99,c=99,d=-99;for(auto&k:mp){fx+=fixo[k.second.p]>=0;a=min(a,k.first.first);b=max(b,k.first.first);c=min(c,k.first.second);d=max(d,k.first.second);}
     printf("seed %d size %zu fixed %d rows %d cols %d\n",i,mp.size(),fx,b-a+1,d-c+1);fflush(stdout);
     fprintf(f,"%zu\n",mp.size());for(auto&k:mp)fprintf(f,"%d %d %d %d %d %d\n",k.first.first,k.first.second,k.second.p,k.second.o,k.second.x,k.second.y);fflush(f);}
  }}
