#include <bits/stdc++.h>
using namespace std;const int K=56,M=937*8;
static float gR[M][K],gL[M][K];int lR[M],lL[M];
void rd(const char*f,void*p,size_t n){FILE*x=fopen(f,"rb");if(fread(p,1,n,x)!=n)puts("ERR");fclose(x);}
int main(){rd("gR.bin",gR,sizeof gR);rd("gL.bin",gL,sizeof gL);rd("lenR.bin",lR,sizeof lR);rd("lenL.bin",lL,sizeof lL);
 static long H[8][8][11]={};long cnt[8]={};
 for(int n=0;n<M;n++){ if(n%8>=4)continue;int st=0;for(int y=3;y<=lR[n]-2;y++)st+=gR[n][y]!=gR[n][y-1];st=min(st,7);cnt[st]++;
  for(int b=0;b<M;b++){if(b/8==n/8||abs(lL[b]-lR[n])>5)continue;
   for(int dy=-5;dy<=5;dy++){int h[200]={},nn=0;
     for(int r=2;r<=lL[b]-2;r++){int s=r+dy;if(s<2||s>lR[n]-2)continue;int g=(int)(gL[b][r]-gR[n][s])+100;h[g]++;nn++;}
     if(nn<12)continue;int m=*max_element(h,h+200);int mm=nn-m;if(mm<8)H[st][mm][dy+5]++;}}}
 for(int st=0;st<8;st++)for(int mm=0;mm<5;mm++){printf("steps %d n=%ld mism %d:",st,cnt[st],mm);for(int k=0;k<11;k++)printf(" %ld",H[st][mm][k]);puts("");}
}
