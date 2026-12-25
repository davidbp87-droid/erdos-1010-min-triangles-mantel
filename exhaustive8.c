// Exhaustive min triangles per edge count, all graphs n<=8 (2^28 for n=8).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
int main(){
 for(int n=4;n<=8;n++){
  int E=n*(n-1)/2; int eu[28],ev[28],k=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[k]=i;ev[k]=j;k++;}
  int best[29]; for(int e=0;e<=E;e++)best[e]=1<<30;
  uint64_t total=1ull<<E;
  for(uint64_t mask=0;mask<total;mask++){
   int adj[8]={0}; int e=__builtin_popcountll(mask);
   uint64_t m=mask;
   while(m){int i=__builtin_ctzll(m);m&=m-1;adj[eu[i]]|=1<<ev[i];adj[ev[i]]|=1<<eu[i];}
   int tri=0;
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1)
     tri+=__builtin_popcount(adj[i]&adj[j]&(~0u<<(j+1)));
   if(tri<best[e])best[e]=tri;
  }
  printf("n=%d min_triangles_by_edges:",n);
  for(int e=0;e<=E;e++)printf(" %d:%d",e,best[e]);
  printf("\n"); fflush(stdout);
 }
 return 0;
}
