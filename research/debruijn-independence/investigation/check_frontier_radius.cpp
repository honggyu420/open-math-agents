// Test the radius-four obstruction on the two smallest defective lifts.
#include "frontier_seed.hpp"
#include <array>
#include <unordered_map>
#include <algorithm>
#include <iostream>
#include <queue>
using namespace std;using U=uint32_t;using W=uint64_t;
constexpr W mask=(W(1)<<33)-1;
W rot(W w,int k=1){return ((w<<k)&mask)|(w>>(33-k));}
W canon(W w){W b=w;for(int k=1;k<33;k++){w=rot(w);b=min(b,w);}return b;}
int period(W w){for(int d:{1,3,11})if(rot(w,d)==w)return d;return 33;}
int main(int argc,char**argv){
 if(argc!=3 || (string(argv[2])!="aab" && string(argv[2])!="abb")) {
     cerr<<"expected the raw order-32 descent seed and target aab or abb\n";return 2;
 }
 FrontierSeed seed(argv[1]);constexpr int radius=4;
 // Both length-11 blocks have five cyclic descents and differ at one bit.
 const string a="01010101011", b="01010101001";
 W root1=canon(stoull(a+a+b,nullptr,2)),root2=canon(stoull(a+b+b,nullptr,2));
 W target=string(argv[2])=="aab"?root1:root2;
 vector<W> C{root1,root2};unordered_map<W,U> ids{{root1,0},{root2,1}};size_t start=0,end=2;
 for(int step=1;step<=radius;step++){
  for(size_t j=start;j<end;j++)for(int b=0;b<33;b++){W y=canon(C[j]^(W(1)<<b));if(ids.emplace(y,C.size()).second)C.push_back(y);}
  start=end;end=C.size();
 }
 cerr<<"circles "<<C.size()<<"\n";
 // Freeze words incident to the exterior. Unrelated deficient circles impose
 // no constraints. An originally sharp or target circle has precisely d
 // possibilities for its unique consecutive pair of zeros.
 struct Word { U w; int val=-1; array<int,2> neck{-1,-1}; };
 struct Circle {array<U,33> words{};bool unconstrained=false;int d;W phases;};
 vector<Circle> circles(C.size());vector<Word> words;unordered_map<U,U> idx;
 vector<bool> queued(C.size(),true);queue<U> q;
 for(U j=0;j<C.size();j++){
  auto& cir=circles[j];W z=C[j];int d=cir.d=period(z);int p=period(z&~rot(z));
  cir.phases=(W(1)<<d)-1;
  cir.unconstrained=p<d && z!=target;
  if (!(z&~rot(z)))cir.unconstrained=true;
  for(int t=0;t<d;t++,z=rot(z)){
   U w=z>>1;auto [it, fresh]=idx.emplace(w,words.size());if(fresh)words.push_back({w});
   U k=it->second;cir.words[t]=k;auto& v=words[k];
   if(v.neck[0]==-1)v.neck[0]=j;else if(v.neck[1]==-1)v.neck[1]=j;else return 1;
   if(!(C[j]&~rot(C[j])))v.val=seed.has(w);
  }
  q.push(j);
 }
 for(auto& w:words)if(w.neck[1]==-1)w.val=seed.has(w.w);
 W phase_mask[34][33]{};
 for(int d:{3,11,33})for(int i=0;i<d;i++)for(int s=0;s<d;s++)
   if(((i-s+d)%d)&1)phase_mask[d][i]|=W(1)<<s;
 while(!q.empty()){
  U j=q.front();q.pop();queued[j]=false;auto& c=circles[j];if(c.unconstrained)continue;
  for(int i=0;i<c.d;i++){auto& w=words[c.words[i]];if(w.val>=0)c.phases&=w.val?phase_mask[c.d][i]:~phase_mask[c.d][i];}
  if(!c.phases){cout<<"impossible radius-four repair, emptied phase set on necklace "<<C[j]<<"\n";return 0;}
  for(int i=0;i<c.d;i++){auto& w=words[c.words[i]];if(w.val>=0)continue;
   W hit=c.phases&phase_mask[c.d][i];if(hit&&hit!=c.phases)continue;
   w.val=hit!=0;for(int other:w.neck)if(other>=0 && other!=j && !queued[other]){queued[other]=true;q.push(other);}
  }
 }
 throw runtime_error("expected an empty local phase set");
}
