#include<algorithm>
#include<array>
#include<fstream>
#include<iostream>
#include<random>
#include<set>
#include<vector>
#include<stdexcept>
using namespace std;
/* Exhaustive fixed-circumference eight-mark selector replay. See eight-descent-layer.md. */
array<uint8_t,50625> tab;
array<uint8_t,189844> perm;
int idx(int m,const int*x,int size){
    int k[5]={};
    for(int j=1;j<size;++j){int d=15*(x[j]-x[0]);k[j-1]=16*(d%m)+(d/m);}
    sort(k,k+size-1);int id=0;for(int j=0;j<size-1;++j)id=15*id+k[j]%16;return id;
}
using Lower=array<int,6>;using Upper=array<int,8>;
set<Lower> patch;
Lower canonical(int m,const int*p) {
 Lower key{};for(int k=1;k<6;++k)key[k]=p[k]-p[0];return key;
}
int leader(int m,const array<int,7>&p) {
 int x[14];for(int i=0;i<7;++i){x[i]=p[i];x[7+i]=p[i]+m;}
 int u[7],f[7],score[7];for(int i=0;i<7;++i){u[i]=tab[idx(m,x+i+1,5)];score[i]=7*x[i]-i*m;}
 for(int i=0;i<7;++i){
  f[i]=(1+u[i])%2;
  if(u[i]!=0 ||u[(i+1)%7]%2)continue;
  int h=(i+6)%7,s[6]={x[h],x[h+2],x[h+3],x[h+4],x[h+5],x[h+6]};
  int id=idx(m,s,6), best=(i+1)%7;
  for(int k=0;k<7;++k) if(k!=i && score[k]>score[best])best=k;
  int bit=1^((7+best-i)%7%2);
  f[i]^=((perm[id/4]>>(2*(id%4)+bit))&1) ^ patch.count(canonical(m,s));
 }
 for(int a=0;a<7;++a){bool valid=1;for(int i=0;i<7;++i)if(i!=a && (7+a-i)%7%2!=f[i])valid=0;if(valid)return a;}
 throw 1;
}
bool switch_value(int m, const array<int,6>&p) {
 // order p,q,b,c,d,e ; physical coordinates increasing
 if(tab[idx(m,p.data()+1,5)]!=0)return false;
 int s[5]={p[0],p[2],p[3],p[4],p[5]};
 int alt=tab[idx(m,s,5)];
 if(alt!=0 && alt%2==0)return false;
 int y[6]={p[1],p[2],p[3],p[4],p[5],p[0]+m};
 int best=0;for(int i=1;i<6;++i)if(7*y[i]-i*m>7*y[best]-best*m)best=i;
 int id=idx(m,p.data(),6);
 return ((perm[id/4]>>(2*(id%4)+best%2))&1) ^ patch.count(canonical(m,p.data()));
}
int anyseven(int m,const array<int,7>&p) {
 int start=-1, gaps=0;
 for(int j=0;j<7;++j)if(((m+p[(j+1)%7]-p[j])%m)%2) {++gaps;start=(j+1)%7;}
 if(gaps==7)return p[leader(m,p)];
 if(gaps!=5) throw 2;
 int x[7],reps[5],ends[5];int r=0;
 for(int j=0;j<7;++j) {
  x[j]=p[(j+start)%7]+((j+start>=7)?m:0);
  if(j && (x[j]-x[j-1])%2){reps[r]=x[j-1];ends[r++]=j-1;}
 }
 reps[r]=x[6];ends[r]=6;
 int winning=tab[idx(m,reps,5)],begin=winning?ends[winning-1]+1:0;
 for(int j=begin;j<ends[winning];++j){
  array<int,6>Q{};Q[0]=0;
  for(int k=0;k<5;++k) Q[k+1]=(reps[k]+m-x[j])%m;
  sort(Q.begin()+1,Q.end());
  if(switch_value(m,Q))return x[j]%m;
 }
 return reps[winning]%m;
}
bool valid(int m,const array<int,8>& x){
 array<int,8>w{};
 for(int j=0;j<8;++j){
  array<int,7>p{};int id=0;for(int k=0;k<8;++k)if(k!=j)p[id++]=x[k];
  w[j]=anyseven(m,p);
 }
 for(int a=0;a<8;++a){
  bool ok=true;
  for(int j=0;j<8;++j)if(j!=a && (m+x[a]-x[j])%m%2!=(m+w[j]-x[j])%m%2)ok=false;
  if(ok)return true;
 }
 return false;
}
int odd_gaps(int m,const int* x,int n) {
 int total=0;for(int j=0;j<n;++j)total+=((m+x[(j+1)%n]-x[j])%m)%2;return total;
}
Upper canon8(int m,const Upper&D) {
 int root=0;while(((m+D[(root+1)%8]-D[root])%m)%2)++root;
 Upper Q{};for(int k=0;k<8;++k)Q[k]=(m+D[(root+k)%8]-D[root])%m;return Q;
}
bool check_affected(int m,const Lower&Q,const set<Upper>& original) {
 vector<int> other;
 for(int j=0;j<m;++j){bool ok=true;for(int q:Q)if((m+j-q)%m<=1 || (m+q-j)%m<=1)ok=false;if(ok)other.push_back(j);}
 for(int a:other) {
  array<int,7>D{};copy(Q.begin(),Q.end(),D.begin());D[6]=a;sort(D.begin(),D.end());
  if(odd_gaps(m,D.data(),7)==7)try{leader(m,D);}catch(int){return false;}
 }
 for(size_t a=0;a<other.size();++a)for(size_t b=a+1;b<other.size();++b){
  if(other[b]-other[a]<2||other[b]-other[a]==m-1)continue;
  Upper D{};copy(Q.begin(),Q.end(),D.begin());D[6]=other[a];D[7]=other[b];sort(D.begin(),D.end());
  if(odd_gaps(m,D.data(),8)!=7)continue;
  if(!valid(m,D) && !original.count(canon8(m,D)))return false;
 }
 return true;
}
long long total=0;
void enumerate(int m,int i,int excess,Upper& x,set<Upper>& failures) {
 if(i==8) {
    ++total;
    if(!valid(m,x)) failures.insert(x);
    return;
 }
 for(int k=0;k<=excess;++k) {
    x[i]=x[i-1]+(i==1?2:3)+2*k;
    enumerate(m,i+1,excess-k,x,failures);
 }
}
int main(int argc,char**argv){
 if(argc<4) {cerr<<"usage: eight five-table universal-seven-table circumference [...]\\n";return 1;}
 ifstream first(argv[1],ios::binary);first.read((char*)tab.data(),tab.size());
 ifstream second(argv[2],ios::binary);second.read((char*)perm.data(),perm.size());
 if(!first||!second) return 1;
 for(int a=3;a<argc;++a){
  int m=atoi(argv[a]);
  if(m<23 || m%2==0 || m%3==0 || m%5==0 || m%7==0) return 1;
  patch.clear();total=0;set<Upper> failures;Upper D{};
  enumerate(m,1,(m-23)/2,D,failures);
  for(const Upper& x:failures){
   Lower q={x[0],x[3],x[4],x[5],x[6],x[7]};
   int alt[5]={q[0],q[2],q[3],q[4],q[5]};
   int substitute=tab[idx(m,alt,5)];
   if(tab[idx(m,q.data()+1,5)]!=0 || (substitute!=0 && substitute%2==0))
       throw std::runtime_error("unavailable proposed switch");
   patch.insert(q);
  }
  for(const auto& Q:patch)
   if(!check_affected(m,Q,{})) throw std::runtime_error("repair damaged a seven or eight necklace");
  cout<<"m="<<m<<" all "<<total<<" eight-point exceptional circles, "
      <<failures.size()<<" initially missing, "<<patch.size()<<" shared switches flipped"<<endl;
 }
}
