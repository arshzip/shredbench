s=open('grow.cpp').read()
a=s.index('Mp grow(');b=s.index('int main(')
new='''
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
'''
m=s[b:].replace('double thr=argc>1?atof(argv[1]):3;','double thr=atof(argv[1]),thr2=atof(argv[2]);bool look=atoi(argv[3]);').replace('grow(i,fixo[i],thr)','grow(i,fixo[i],thr,thr2,look)')
open('grow2.cpp','w').write(s[:a]+new+m)
