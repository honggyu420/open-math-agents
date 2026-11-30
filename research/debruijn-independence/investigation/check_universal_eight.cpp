/* Verify the eight-point certificate directly against its deletion equations.
   Fixed geometric/affine comparisons use the coarse chamber. Ambiguous affine
   maxima branch with exact strict difference constraints on fractional parts. */
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <cstdlib>
using namespace std;
constexpr int M=1000003;
array<uint8_t,50625> five_tab;
array<uint8_t,189844> table;
array<uint8_t,900> cutoff;
using Points=vector<int>;
struct Group {int j,x;};
struct Constraint {int a,b,d;};
struct Alternative {int chosen;vector<vector<Constraint>> terms;};
struct Lower {vector<Alternative> alternatives;};
using Cands=vector<Alternative>;
std::vector<uint64_t> late_ties;
bool use_context;
long long cells=0,assignments=0,infeasible=0,ambiguous=0;
struct Geometry {
 array<int,8> site,bin,rank,pi;
 Points all{0,1,2,3,4,5,6,7};
 array<Lower,256> lower;
 array<bool,256> modified{};
 array<int,256> fixed{};
 array<int,256> marked{};
 array<Points,256> shape;
 vector<int> uncertainties;
 vector<Constraint> conditions;
 int maskof(const Points& S){int v=0;for(int x:S)v|=1<<x;return v;}
 int parity(int a,int b){return ((M+site[b]-site[a])%M)%2;}
 int key(const Points&S){
  int ord[7];int n=0;
  for(size_t i=1;i<S.size();++i){int d=15*((M+site[S[i]]-site[S[0]])%M);ord[n++]=16*(d%M)+d/M;}
  sort(ord,ord+n);int id=0;for(int i=0;i<n;++i)id=15*id+ord[i]%16;
  return id;
 }
 int oldfive(const Points&S) {return S[five_tab[key(S)]];}
 vector<vector<Group>> runs(const Points&S) {
  int n=S.size(),start=-1;for(int i=0;i<n;++i)if(parity(S[i],S[(i+1)%n])){start=(i+1)%n;break;}
  if(start<0)throw 1;
  vector<vector<Group>> r;
  for(int k=0;k<n;++k){int i=(start+k)%n,x=site[S[i]]+M*((k+start)/n);
   if(!k||(x-r.back().back().x)%2)r.emplace_back();
   r.back().push_back({S[i],x});
  }return r;
 }
 int low(const Points&S,bool contextual) {
  auto R=runs(S);int n=R.size();
  if(n==1){for(auto g:R[0])if(3*g.x>3*R[0].back().x-2*M)return g.j;}
  Points reps;for(auto& a:R)reps.push_back(a.back().j);
  if(n==5)return oldfive(reps);
  if(n!=3)throw 2;
  int w=0;for(int i=1;i<3;++i)if(3*R[i].back().x-i*M>3*R[w].back().x-w*M)w=i;
  int t=R[w].back().x,u=(w+1)%3,v=(w+2)%3;
  int b=R[u].back().x+M*((w+1)/3)-t,c=R[v].back().x+M*((w+2)/3)-t;
  int bbin=15*b/M,br=15*b%M,cbin=15*c/M,cr=15*c%M,off=2*((15*bbin+cbin)*2+(br<cr));
  for(auto g:R[w]){
   if(g.x==t)return g.j;
   if(3*c-2*M>3*b-M && 3*(g.x-t)<=3*c-2*M)continue;
   int d=15*(M+g.x-t),yb=d/M,yr=d%M,f=(br<yr)+(cr<yr);
   if(yb<cutoff[off]||(yb==cutoff[off]&&f<cutoff[off+1]))continue;
   bool ok=true;
   if(contextual)for(size_t i=0;i+1<R[v].size();++i){
    int k=key({g.j,R[w].back().j,R[u].back().j,R[v][i].j,R[v].back().j});
    if(k==((9*15+4)*15+9)*15+5||k==((4*15+9)*15+5)*15+8)ok=false;
   }
   if(ok)return g.j;
  }throw 3;
 }
 int sign(Constraint c){
  if(c.a==c.b)return c.d>0?1:-1;
  if(c.d>=7 || (c.d>=0&&rank[c.a]>rank[c.b]))return 1;
  if(c.d<=-7 || (c.d<=0&&rank[c.a]<rank[c.b]))return -1;
  return 0;
 }
 // Strict integer difference constraints are feasible iff they have a solution
 // on the eighth-grid: every simple cycle has at most eight variables, so
 // scaling by eight allows a unit of slack on each strict edge.
 bool feasible(){
  if(conditions.empty())return true;
  int byrank[8],w[8]={};for(int j=0;j<8;++j)byrank[rank[j]]=j;
  auto edge=[&](int a,int b,int d){if(w[a]<w[b]+d){w[a]=w[b]+d;return true;}return false;};
  for(int t=0;t<8;++t){bool update=false;for(int i=1;i<8;++i)update|=edge(byrank[i],byrank[i-1],1);
   update|=edge(byrank[0],byrank[7],-55);for(auto c:conditions)update|=edge(c.a,c.b,1-8*c.d);
   if(!update)return true;
  }return false;
 }
 Points candidates(const Points&S,const array<int,256>& selected){
  int mask=maskof(S);Points a;
  for(int v:S){bool ok=true;for(int j:S)if(j!=v&&parity(j,v)!=parity(j,selected[mask^(1<<j)]))ok=false;
   if(ok)a.push_back(v);}
  return a;
 }
 // A six-mask with two permitted leaders is resolved by the packed affine
 // table. For a potentially winning affine score, record all undecided
 // comparisons needed for that score to beat the other five.
 void six(int mask) {
  auto&S=shape[mask];auto R=runs(S);Lower& out=lower[mask];
  if(R.size()!=5){out.alternatives.push_back({low(S,use_context),{}});return;}
  Points possible=candidates(S,marked);
  if(possible.size()==1){out.alternatives.push_back({possible[0],{}});return;}
  if(possible.size()!=2)throw 4;
  int start=0;while(parity(S[start],S[(start+1)%6]))++start;
  Points q;for(int i=0;i<6;++i)q.push_back(S[(start+i)%6]);
  int id=key(q),code=(table[id/4]>>(2*(id%4)))&3;
  if(code==0||code==3){out.alternatives.push_back({q[code==0?1:0],{}});return;}
  Points marks;int score[6];
  for(int i=0;i<6;++i){int j=q[(i+1)%6];marks.push_back(j);score[i]=7*bin[j]+105*(j<q[1])-15*i;}
  vector<vector<Constraint>> options[2];
  for(int i=0;i<6;++i){vector<Constraint> need;bool ok=true;
   for(int k=0;k<6;++k)if(k!=i){Constraint c{marks[i],marks[k],score[i]-score[k]};int v=sign(c);
    if(v<0){ok=false;break;}if(!v)need.push_back(c);}
   if(ok)options[(code>>(i%2))&1].push_back(need);
  }
  for(int b=0;b<2;++b)if(options[b].size())out.alternatives.push_back({q[b?0:1],options[b]});
  if(out.alternatives.empty())throw 5;
  if(out.alternatives.size()>1)uncertainties.push_back(mask);
 }
 int oldscan(const Points&S){
  auto R=runs(S);Points reps;for(auto&g:R)reps.push_back(g.back().j);
  int right=oldfive(reps),w=find(reps.begin(),reps.end(),right)-reps.begin();
  int bits=maskof(reps);for(Group x:R[w])if(x.j==right||fixed[bits|(1<<x.j)]==x.j)return x.j;
  throw 6;
 }
 // Root a binary seven-mark choice at the earlier endpoint of its even gap.
 uint64_t tie_key(int mask,int left){
  const auto& S=shape[mask];
  int n=S.size(),start=find(S.begin(),S.end(),left)-S.begin();
  Points order;
  for(int i=0;i<n;++i)order.push_back(S[(i+start)%n]);
  uint64_t k=key(order);
  for(int i=0;i<7;++i)k=2*k+parity(order[i],order[(i+1)%7]);
  for(int i=0;i<7;++i)k=2*k+parity(order[i],fixed[mask^(1<<order[i])]);
  return k;
 }
 void inspect(){
  ++assignments;
  for(int j=0;j<8;++j) {
   int mask=255^(1<<j);
   const auto& S=shape[mask];
   int odd=runs(S).size();
   if(odd<=3){fixed[mask]=low(S,use_context);continue;}
   if(odd==5&&!modified[mask]){fixed[mask]=oldscan(S);continue;}
   Points candidates7=candidates(S,fixed);
   if(candidates7.empty()||candidates7.size()>2)throw std::runtime_error("invalid seven domain");
   int value=candidates7[0];
   if(candidates7.size()==2){
    int a=candidates7[0],b=candidates7[1];if(parity(a,b))swap(a,b);
    value=std::binary_search(late_ties.begin(),late_ties.end(),tie_key(mask,a))?b:a;
   }
   fixed[mask]=value;
  }
  bool covered=!candidates(all,fixed).empty();
  if(covered!=use_context){
   std::cerr<<"coarse eight positions";for(int i=0;i<8;++i)std::cerr<<" "<<8*bin[i]+rank[i];std::cerr<<std::endl;
   throw std::runtime_error("eight deletion coverage mismatch");
  }
 }
 // For each feasible selection of affine maxima, verify the eight deletion
 // equalities directly. Unique-endpoint children need no geometric branching.
 void assignments_for(int k,bool exact){
  if(k==(int)uncertainties.size()){inspect();return;}
  int mask=uncertainties[k];int begin=conditions.size();for(const auto&a:lower[mask].alternatives){
   fixed[mask]=a.chosen;
   if(!exact){assignments_for(k+1,false);continue;}
   for(const auto&term:a.terms){conditions.insert(conditions.end(),term.begin(),term.end());
    if(feasible())assignments_for(k+1,true);else ++infeasible;
    conditions.resize(begin);
   }
  }
 }
 void run(const uint8_t* grid,bool exact){
  for(int i=0;i<8;++i){bin[i]=grid[i]/8;rank[i]=grid[i]%8;int p=(grid[8]>>i)&1;pi[i]=p;site[i]=2*((grid[i]*M-p*120+120)/240)+p;}
  for(int mask=0;mask<256;++mask){for(int j:all)if(mask>>j&1)shape[mask].push_back(j);}
  for(int mask=0;mask<256;++mask)if(shape[mask].size()==5){
   marked[mask]=low(shape[mask],use_context);modified[mask]=use_context && marked[mask]!=low(shape[mask],false);
  }
  for(int mask=0;mask<256;++mask)if(shape[mask].size()==6){six(mask);fixed[mask]=lower[mask].alternatives[0].chosen;
   for(int j:shape[mask])modified[mask]|=modified[mask^(1<<j)];
  }
  for(int mask=0;mask<256;++mask)if(shape[mask].size()==7)for(int j:shape[mask])modified[mask]|=modified[mask^(1<<j)];
  ambiguous+=!uncertainties.empty();assignments_for(0,exact);++cells;
 }
};
int main(int argc,char** argv){
 if(argc!=7)throw std::runtime_error("supply five, six, cutoff, late-key, geometry files, and mode");
 std::ifstream a(argv[1],ios::binary),b(argv[2],ios::binary),c(argv[3],ios::binary);
 a.read((char*)five_tab.data(),five_tab.size());b.read((char*)table.data(),table.size());
 c.read((char*)cutoff.data(),cutoff.size());if(!a||!b||!c)throw std::runtime_error("missing input tables");
 std::ifstream ties(argv[4],ios::binary);
 uint8_t bytes[8];
 while(ties.read((char*)bytes,8)){uint64_t id=0;for(int h=7;h>=0;--h)id=(id<<8)|bytes[h];late_ties.push_back(id);}
 if(!std::is_sorted(late_ties.begin(),late_ties.end()))throw std::runtime_error("unordered tie keys");
 std::string mode=argv[6];
 if(mode!="context"&&mode!="old")throw std::runtime_error("unknown verification mode");
 use_context=mode=="context";
 std::ifstream data(argv[5],ios::binary);uint8_t x[9];
 while(data.read((char*)x,9)){Geometry g;g.run(x,true);}
 if(!cells)throw std::runtime_error("no geometries");
 std::cout<<(use_context?"context accepted":"original rejected")<<" all "<<cells<<" coarse chambers, "
          <<assignments<<" feasible branch combinations, "<<infeasible<<" inconsistent branches discarded"<<std::endl;
}
