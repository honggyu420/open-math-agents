/* Count the exact 105-grid volume of failed eight-point insertions.
   The coarse pass only discards anchors where all conservatively possible score
   orders and threshold placements succeed. Every survivor is refined exactly.
   Optional output records four anchors for independent physical-coordinate replay. */
#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <iostream>
#include <fstream>
#include <numeric>
using namespace std;
using Six=array<int,6>;using Seven=array<int,7>;
unsigned char five_table[50625], repair_table[189844];
struct Query{int coef[7][2]{},base[7]{};};
int key(int m,const int*x,int n){
 array<int,5> sortby{};for(int i=1;i<n;++i){int d=15*(x[i]-x[0]);sortby[i-1]=16*(d%m)+d/m;}
 sort(sortby.begin(),sortby.begin()+n-1);int id=0;for(int i=0;i<n-1;++i)id=15*id+sortby[i]%16;return id;
}
Query makequery(const Six&r,int z){
 int x[14];for(int i=0;i<6;++i)x[i]=r[i];x[6]=z;
 for(int i=0;i<7;++i)x[7+i]=x[i]+180;
 Query q;int u[7];for(int i=0;i<7;++i)u[i]=five_table[key(180,x+i+1,5)];
 for(int j=0;j<7;++j){q.base[j]=(1+u[j])%2;
  if(u[j]!=0||u[(j+1)%7]%2)continue;
  int h=(j+6)%7, pts[6]={x[h],x[h+2],x[h+3],x[h+4],x[h+5],x[h+6]};int id=key(180,pts,6);
  for(int b=0;b<2;++b){
   q.coef[j][b]=(repair_table[id/4]>>(2*(id%4)+b))&1;
  }
 }
 return q;
}
struct L{int k,M,H;};
L label(const Query&q,int top,int next){
 int forecast=0,M=0;
 for(int j=0;j<7;++j){
  int target=(top==j?next:top),b=1^((7+target-j)%7%2);
  int flip=q.coef[j][b];
  if(!j)M=flip;
  forecast|=(q.base[j]^flip)<<j;
 }
 for(int a=0;a<7;++a){bool good=true;for(int j=0;j<7;++j)if(j!=a&&((forecast>>j)&1)!=(7+a-j)%7%2)good=false;
  if(good)return {(a+1)%7,M,(forecast>>1)&1};
 }
 return {-1,M,(forecast>>1)&1};
}
bool fails(const L&p,const L&q){
 if(q.k!=2&&q.k!=4&&q.k!=6)return false;
 bool eq=p.k==0,ea=p.M&&!q.M;
 if(q.k!=2||!q.H)return eq||ea;
 return eq&&!ea;
}
struct Inequality{int a,b,d;}; // d+g_a-g_b>0; g_i=7*f_i.
int logic(Inequality c){
 if(c.a==c.b)return c.d>0?1:-1;
 if(c.d>=7||(c.d>=0&&c.a>c.b))return 1;
 if(c.d<=-7||(c.d<=0&&c.a<c.b))return -1;
 return 0;
}
Inequality rev(Inequality c){return {c.b,c.a,-c.d};}
struct Conditions{
 bool ok=true;
 void add(Inequality c) { if(logic(c)<0)ok=false; }
};
struct Entry{int interval,phase;L value;};
struct Placement{int loc; Conditions conditions;};
long long bad_anchors=0, possible_anchors=0;
std::ofstream sample_output;
int sampled_anchors=0;
long long exact_bad_cells(const Six& bin,const Six& rank,int start,const vector<Query>& queries){
 long long total=0;bool sampled_this_chamber=false;
 for(int code=0;code<16807;++code) {
  long long before=total;
  Six fractional{},x{},score{};int z=code;
  for(int i=1;i<6;++i){fractional[i]=6*(z%7)+i;z/=7;}
  sort(fractional.begin()+1,fractional.end());
  for(int i=0;i<6;++i){x[i]=42*bin[i]+fractional[rank[i]];score[i]=7*x[i]-630*i;}
  int top=max_element(score.begin(),score.end())-score.begin();
  int next=(top+1)%6;for(int j=0;j<6;++j)if(j!=top&&score[j]>score[next])next=j;
  int cross1=x[next]+90*(6-next),cross2=x[top]+90*(6-top);
  int previous[2][2][7]{};
  for(int i=0;i<(int)queries.size();++i) {
   int slot=start+i,low=42*(slot/6)+fractional[slot%6];
   int high=42*((slot+1)/6)+fractional[(slot+1)%6];
   for(int ph=0;ph<3;++ph){
    int lo=low,hi=high;
    if(ph>=1)lo=max(lo,cross1);if(ph>=2)lo=max(lo,cross2);
    if(ph<=1)hi=min(hi,cross2);if(!ph)hi=min(hi,cross1);
    if(lo>=hi)continue;
    L l=label(queries[i],ph==2?6:top,ph==0?next:ph==1?6:top);
    if(l.k<0)throw std::runtime_error("invalid lower seven");
    int buckets[7];buckets[6]=hi-lo;
    for(int f=0;f<6;++f) buckets[f]=(hi+5-f)/6-(lo+5-f)/6;
    for(int leader0=0;leader0<2;++leader0)for(int move=0;move<2;++move)
     if(fails({leader0?0:1,move,0},l))
      for(int f=0;f<=6;++f)total+=(long long)previous[leader0][move][f]*buckets[f];
    for(int f=0;f<=6;++f)previous[l.k==0][l.M][f]+=buckets[f];
   }
  }
  if(total>before && sample_output.is_open() && sampled_anchors<4 && !sampled_this_chamber) {
   for(int a:x)sample_output<<a<<" ";
   sample_output<<total-before<<char(10);
   sampled_this_chamber=true;++sampled_anchors;
  }
 }
 return total;
}

int main(int argc,char**argv){
 if(argc<3||argc>4)throw std::runtime_error("supply five-point and packed seven-point tables");
 if(argc==4)sample_output.open(argv[3]);
 ifstream f(argv[1],ios::binary);f.read((char*)five_table,sizeof(five_table));
 ifstream v(argv[2],ios::binary);v.read((char*)repair_table,sizeof(repair_table));
 if(!f||!v)throw std::runtime_error("incomplete table");
 long long badcells=0;
 for(int chamber=0;chamber<759375;++chamber){
  Six r{},rank{},bin{},score{};
  int code=chamber;for(int i=1;i<6;++i){r[i]=2*(6*(code%15)+i);code/=15;}sort(r.begin(),r.end());
  for(int i=0;i<6;++i){rank[i]=r[i]/2%6;bin[i]=r[i]/12;score[i]=7*bin[i]-15*i;}
  int start=r[5]/2,finish=90;
  vector<Query> queries;
  for(int z=start;z<finish;++z)queries.push_back(makequery(r,2*z+1));
  auto comp=[&](int a,int b){return Inequality{rank[a],rank[b],score[a]-score[b]};};
  auto wall=[&](int a,int pos){return Inequality{rank[a],pos%6,7*(bin[a]-pos/6)+15*(6-a)};};
  vector<Placement> locs[6];
  for(int i=0;i<6;++i){
   for(int pos=start-1;pos<=finish;++pos){
    Conditions c;
    if(pos>=start)c.add(wall(i,pos));
    if(pos<finish)c.add(rev(wall(i,pos+1)));
    if(c.ok)locs[i].push_back({pos,c});
   }
  }
  bool bad=false;
  for(int top=0;top<6;++top)for(int next=0;next<6;++next)if(top!=next){
   Conditions order;order.add(comp(top,next));for(int j=0;j<6;++j)if(j!=top&&j!=next)order.add(comp(next,j));
   if(!order.ok)continue;
   vector<array<L,3>> values;
   for(const auto&q:queries)values.push_back({label(q,top,next),label(q,top,6),label(q,6,top)});
   for(auto& P:locs[next])for(auto& Q:locs[top]){
    if(P.loc>Q.loc)continue;
    bool seen[2][2]{};
    for(int idx=0;!bad && idx<(int)queries.size();++idx){
     int z=idx+start;
     for(int phase=0;phase<3;++phase) {
      if(phase==0&&z>P.loc)continue;
      if(phase==1&&(z<P.loc||z>Q.loc))continue;
      if(phase==2&&z<Q.loc)continue;
      L l=values[idx][phase];
      if(l.k<0)continue;
      for(int k=0;k<2;++k)for(int a=0;a<2;++a)
       if(seen[k][a]&&fails({k?0:1,a,0},l))bad=true;
      seen[l.k==0][l.M]=true;
     }
    }
    if(bad)break;
   }
   if(bad)break;
  }
  if(bad){
   ++possible_anchors;
   long long rejected=exact_bad_cells(bin,rank,start,queries);
   if(rejected){++bad_anchors;badcells+=rejected;}
  }
 }
 cout<<"possible coarse anchors "<<possible_anchors<<", actual bad coarse anchors "<<bad_anchors
     <<", rejected eight-point chambers "<<badcells<<" / 140710042265625"<<endl;
}
