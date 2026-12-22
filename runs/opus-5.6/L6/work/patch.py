s=open('grow.cpp').read()
i=s.index('int main(')
s=s[:i]+'''int main(int argc,char**argv){init();priors();Mp mp=grow(atoi(argv[1]),fixo[atoi(argv[1])],atof(argv[2]));vector<char> used(N,0);for(auto&k:mp)used[k.second.p]=1;
 set<pair<int,int>> fr;for(auto&k:mp)for(int s=0;s<4;s++){pair<int,int> q={k.first.first+DR[s],k.first.second+DC[s]};if(!mp.count(q))fr.insert(q);}
 printf("size %zu\\n",mp.size());for(auto q:fr){auto v=slot(mp,used,q.first,q.second);printf("(%d,%d) n=%zu:",q.first,q.second,v.size());for(size_t i=0;i<min<size_t>(4,v.size());i++)printf(" [%d/%d %.1f nn%d]",v[i].p,v[i].o,v[i].s,v[i].nn);puts("");}
}'''
open('front.cpp','w').write(s)
