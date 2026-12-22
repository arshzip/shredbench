#include <bits/stdc++.h>
using namespace std;const int N=937,K=56,M=N*8;
static float gR[M][K],gL[M][K];int lR[M],lL[M];int fixo[N];int C[N][8][4][2];
void rd(const char*f,void*p,size_t n){FILE*x=fopen(f,"rb");if(fread(p,1,n,x)!=n)puts("ERR");fclose(x);}
int comp(int o,int G){int k=o%4,f=o/4,Kk=G%4,F=G/4;return ((k+(f?4-Kk:Kk))%4)+4*(f^F);}
// profiles in own coords for side s: 0 right,1 bottom,2 left,3 top ; for (piece,o). pos along side starts at corner
// value: outward coordinate absolute (in oriented piece coords)
struct Side{int st,len;int v[K];};
Side SD[M][4];double LP[M][4];
int W[N][8],HH[N][8];
void init(){rd("gR.bin",gR,sizeof gR);rd("gL.bin",gL,sizeof gL);rd("lenR.bin",lR,sizeof lR);rd("lenL.bin",lL,sizeof lL);rd("fix.bin",fixo,sizeof fixo);rd("Ci.bin",C,sizeof C);
 for(int i=0;i<N;i++)for(int o=0;o<8;o++){int m=i*8+o;
  auto&r=SD[m][0];r.st=C[i][o][1][1];r.len=lR[m]+1;for(int y=0;y<r.len;y++)r.v[y]=(int)gR[m][y];
  auto&l=SD[m][2];l.st=C[i][o][0][1];l.len=lL[m]+1;for(int y=0;y<l.len;y++)l.v[y]=(int)gL[m][y];}
 // bottom of (i,o): transpose (swap x,y) => orientation o' = transpose; find: transpose = rot90ccw then flip? determined by brute: T index
 // transpose of array a: a.T = flip(rot90(a,k)) ; rot90(a,1)=a.T[::-1]; rot90(a,3)=a[::-1].T = a.T[:, ::-1] ; so a.T = rot90(a,3)[:,::-1] => G=4+3=7
 for(int i=0;i<N;i++)for(int o=0;o<8;o++){int m=i*8+o,t=i*8+comp(o,7);SD[m][1]=SD[t][0];SD[m][3]=SD[t][2];}
}
// match A side s with B opposite, B shifted along by d so that B.st+off: alongA = alongB + sh. returns true, normal offset nb = pos of B rel to A in normal direction (no gap)
inline bool mt(const Side&a,const Side&b,int sh,int&nrm,int minov=10){ // sh = along coordinate of B origin minus A origin
  int lo=max(a.st+2,b.st+2+sh),hi=min(a.st+a.len-3,b.st+b.len-3+sh);if(hi-lo+1<minov)return false;
  int d=a.v[lo-a.st]-b.v[lo-sh-b.st];
  for(int t=lo+1;t<=hi;t++)if(a.v[t-a.st]-b.v[t-sh-b.st]!=d)return false;nrm=d;return true;}
void priors(){ // LP: -ln prob random match at specific shift
 for(int m=0;m<M;m++)for(int s=0;s<2;s++){ if(s==1){continue;} }
 vector<int> smp;mt19937 g(1);for(int k=0;k<4000;k++)smp.push_back(g()%M);
 #pragma omp parallel for
 for(int m=0;m<M;m++)for(int s=0;s<4;s++){const Side&a=SD[m][s];int c=0,n=0;for(int b:smp){if(b/8==m/8)continue;const Side&q=SD[b][(s+2)%4];if(abs(q.len-a.len)>4)continue;for(int d:{-3,-2,2,3}){int nr;n++;if(mt(a,q,a.st-q.st+d,nr))c++;}}
  int st=0;for(int y=3;y<=a.len-3;y++)st+=a.v[y]!=a.v[y-1];double e=-log((c+0.5)/(n+1.0));if(c<4)e=max(st>=3?8.6+1.7*(st-3):e,min(e,8.0));LP[m][s]=e;}
}
