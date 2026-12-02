// C++17. See the companion reduction for the lifting theorem.
// emit M CNF; pack M MODEL RANKS; check M RANKS. The compact rank stream
// uses lexicographic clockwise gap lists, pure shapes first, by size.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <sstream>
#include <unordered_map>
#include <vector>
using Word = uint64_t;
struct Necklace { Word bits; int var; int size; };
int m, variables;
Word universe;
std::vector<Necklace> shapes;
std::unordered_map<Word,int> ids;
size_t boundary;
long long clauses, checks;
FILE* output;
Word rotate_to_zero(Word w,int r) { return ((w>>r)|(r?(w<<(m-r)):0))&universe; }
int clockwise(int a,int b) {return (b-a+m)%m;}
int first(Word w) { if(!w) throw std::logic_error("empty set"); return __builtin_ctzll(w); }
int pure_root(Word w) {
    Word best=0; int root=-1;
    for(Word rest=w;rest;rest&=rest-1) {
        int i=first(rest); Word rotated=rotate_to_zero(w,i), diff=rotated^best;
        if(diff && (rotated&(diff&-diff))) {best=rotated;root=i;}
    }
    return root;
}
std::vector<int> sites(Word w) {
    std::vector<int> a;
    for(;w;w&=w-1) a.push_back(first(w));
    return a;
}
void enumerate(int k,int i,int loc,int spare,Word w,bool almost) {
    if(i==k-1) {
        if(!almost && pure_root(w)!=0) return;
        const int index=static_cast<int>(shapes.size());
        if(!ids.emplace(w,index).second) throw std::logic_error("duplicate");
        shapes.push_back({w,variables+1,k}); variables+=almost?1:k;
        return;
    }
    for(int extra=0;extra<=spare;extra++) {
        int next=loc+(i==0 && almost?2:3)+2*extra;
        enumerate(k,i+1,next,spare-extra,w|(Word(1)<<next),almost);
    }
}
void enumerate_all() {
    for(int k=1;3*k<=m;k+=2) enumerate(k,0,0,(m-3*k)/2,1,false);
    boundary=shapes.size();
    for(int k=2;3*k-1<=m;k+=2) enumerate(k,0,0,(m-3*k+1)/2,1,true);
}
void binary(int a,int b) {
    std::fprintf(output,"%d %d 0\n",a,b); clauses++;
}
void build() {
    for(size_t index=0;index<shapes.size();++index){
        auto [w,v,k]=shapes[index]; auto a=sites(w);
        if(index<boundary) {
            for(int rank=0;rank<k;rank++) std::fprintf(output,"%d ",v+rank);
            std::fputs("0\n",output);clauses++;
            if(k==1) continue;
            for(int j=0;j<k;j++) {
                int root=a[(j+k-1)%k];
                Word canon=rotate_to_zero(w^(Word(1)<<a[j]),root);
                int y=shapes.at(ids.at(canon)).var;
                int q=a[(j+1)%k], p=root;
                for(int rank=0;rank<k;rank++) if(rank!=j) {
                    int parity=clockwise(a[j],a[rank])%2;
                    if((clockwise(a[j],p)%2)==(clockwise(a[j],q)%2)) throw std::logic_error("endpoint colors");
                    binary(-v-rank,(clockwise(a[j],q)%2==parity)?y:-y);
                }
            }
        } else {
            for(int j=0;j<2;j++){
                Word child=w^(Word(1)<<a[j]);
                int root=pure_root(child);
                Word canon=rotate_to_zero(child,root);
                auto coordinates=sites(canon);
                auto c=shapes.at(ids.at(canon));
                for(int r=0;r<c.size;r++) {
                    int actual=(root+coordinates[r])%m;
                    if(clockwise(a[j],actual)%2!=clockwise(a[j],a[1-j])%2)
                        binary(j==0?-v:v,-c.var-r);
                }
            }
        }
    }
}
std::vector<unsigned char> pack(const char* file) {
    std::ifstream f(file); if(!f) throw std::runtime_error("open model");
    std::string head; bool sat=false; std::vector<char> positive(variables+1);
    std::string line;
    while(std::getline(f,line)) {
        std::istringstream fields(line);
        fields>>head;
        if(head=="s") { fields>>head; sat|=head=="SATISFIABLE"; }
        else if(head=="v") {
            int x; while(fields>>x) if(x>0) positive.at(x)=true;
        }
    }
    if(!sat) throw std::runtime_error("no SAT model");
    std::vector<unsigned char> ranks;
    for(size_t n=0;n<shapes.size();n++) {
        auto s=shapes[n];
        if(n>=boundary) ranks.push_back(positive[s.var]);
        else {
            int r=0; while(r<s.size && !positive.at(s.var+r)) r++;
            if(r==s.size) throw std::runtime_error("no leader");
            ranks.push_back(r);
        }
    } return ranks;
}
int bare_leader(Word w, const std::vector<unsigned char>& ranks) {
    auto p=sites(w);
    int root=-1;
    for(size_t i=0;i<p.size();i++)
        if(p.size()>1 && clockwise(p[i],p[(i+1)%p.size()])%2==0) {
            if(root!=-1) throw std::logic_error("outside skeleton");
            root=p[i];
        }
    bool almost=root!=-1;
    if(!almost) root=pure_root(w);
    Word canon=rotate_to_zero(w,root);
    int r=ranks.at(ids.at(canon));
    if(r<0 || r>=(almost?2:int(p.size())))throw std::runtime_error("bad rank");
    return (root+sites(canon).at(r))%m;
}
void check(const std::vector<unsigned char>& ranks) {
    if(ranks.size()!=shapes.size())throw std::runtime_error("wrong length");
    for(size_t n=0;n<shapes.size();n++) {
        Word w=shapes[n].bits; int leader=bare_leader(w,ranks);
        auto a=sites(w);
        for(size_t j=0;j<(n<boundary?a.size():2);j++) {
            if(leader==a[j]) continue;
            int next=bare_leader(w^(Word(1)<<a[j]),ranks);
            if(clockwise(a[j],next)%2!=clockwise(a[j],leader)%2)
                throw std::runtime_error("deletion parity violation");
            checks++;
        }
    }
    std::cout<<"checked "<<checks<<" required skeleton deletions\n";
}
int main(int argc,char**argv){
 try{
    if(argc<4) throw std::runtime_error("usage: emit M CNF | pack M MODEL RANKS | check M RANKS");
    m=std::stoi(argv[2]);if(m<5||m>61||m%2==0)throw std::runtime_error("odd prime 5..61 required");
    for(int t=3;t*t<=m;t+=2)if(m%t==0)throw std::runtime_error("prime required");
    universe=(Word(1)<<m)-1; enumerate_all();
    std::cout<<m<<": "<<boundary<<" pure, "<<shapes.size()-boundary<<" one-even, "<<variables<<" variables\n";
    std::string mode=argv[1];
    if(mode=="emit") {
       output=std::fopen(argv[3],"w+"); if(!output)throw std::runtime_error("open CNF");
       std::fprintf(output,"%80s\n","");build();
       std::rewind(output);std::fprintf(output,"p cnf %d %lld",variables,clauses);
       if(std::fclose(output))throw std::runtime_error("write failed");
       std::cout<<clauses<<" clauses\n";
    } else if(mode=="pack" && argc==5) {
       auto ranks=pack(argv[3]);check(ranks);std::ofstream out(argv[4],std::ios::binary);
       out.write(reinterpret_cast<const char*>(ranks.data()),ranks.size());if(!out)throw std::runtime_error("write ranks");
    } else if(mode=="check") {
       std::ifstream f(argv[3],std::ios::binary);check({std::istreambuf_iterator<char>(f),std::istreambuf_iterator<char>()});
    } else throw std::runtime_error("bad mode");
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}return 0;
}
