// Certifying search for an extremal even-order binary de Bruijn independent set.
// The graph certificate and its integer-only verifier are independent of floating-point guidance.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>
using Word=uint32_t;
using std::vector;
struct Orbit {Word first,possible; unsigned len; unsigned parity;};
struct Cnf {
    FILE* file=nullptr;
    int64_t clauses=0;
    vector<int> parent, code;
    vector<unsigned char> rank;
    bool enumerate=true;
    explicit Cnf(int n):parent(n+1),code(n+1),rank(n+1) {
        for(int i=0;i<=n;i++)parent[i]=i;
    }
    int find(int lit) {
        if(lit<0)return -find(-lit);
        if(parent[lit]==lit)return lit;
        return parent[lit]=find(parent[lit]);
    }
    void merge(int a,int b) {
        int x=find(a),y=find(b);
        if(x==-y)throw std::runtime_error("incompatible opposite equivalences");
        if(x==y)return;
        if(rank[std::abs(x)]<rank[std::abs(y)])std::swap(x,y);
        int rx=std::abs(x),ry=std::abs(y);
        parent[ry]=(y>0?x:-x);
        if(rank[rx]==rank[ry])++rank[rx];
    }
    int lookup(int lit) const {return lit>0?code[lit]:-code[-lit];}
    void imply(int a,int b,int guard) {
        if(enumerate)return;
        a=lookup(a);b=lookup(b);if(guard)guard=lookup(guard);
        if(a==b || (guard && (guard==b || guard==-a)))return;
        if(guard && guard!=a && guard!=-b)fprintf(file,"%d ",-guard);
        if(a!=-b)fprintf(file,"%d ",-a);
        fprintf(file,"%d 0\n",b);
        ++clauses;
    }
    void equivalent(int a,int b,int guard) {
        if(enumerate) {if(!guard)merge(a,b);}
        else {imply(a,b,guard);imply(b,a,guard);}
    }
    int prepare(const char *path, const char *mapfile) {
        int total=0;
        for(unsigned i=1;i<parent.size();i++){
            int x=find(i);int v=std::abs(x);
            if(!code[v])code[v]=++total;
        }
        vector<int> equiv(code.size()-1);
        for(unsigned i=1;i<parent.size();i++){
            int x=find(i);equiv[i-1]=x>0?code[x]:-code[-x];
        }
        for(unsigned i=1;i<parent.size();i++)code[i]=equiv[i-1];
        std::ofstream out(std::string(mapfile)+".equiv",std::ios::binary);
        out.write((char*)equiv.data(),equiv.size()*sizeof(int));
        file=fopen(path,"w+");
        if(!file)throw std::runtime_error("cannot write cnf");
        fprintf(file,"%-76s\n","p cnf 0 0");
        enumerate=false;
        return total;
    }
    void finish(int vars) {
        fseek(file,0,SEEK_SET);fprintf(file,"p cnf %d %lld",vars,(long long)clauses);
        fclose(file);
    }
};
struct Search {
    int n; Word M;
    vector<int8_t> values;
    vector<int> ranks;
    vector<uint64_t> free_mask;
    int id(Word w) const {
        if(values[w])return 0;
        int bit=w&63;return 1+ranks[w>>6]+std::popcount(free_mask[w>>6]&((uint64_t(1)<<bit)-1));
    }
    using OrbitWords = std::array<Word, 31>;
    OrbitWords orbit_words(const Orbit &o) const {
        OrbitWords words{};
        Word v = o.first;
        for (unsigned i = 0; i < o.len; ++i) {
            words[i] = v;
            v = ((v << 1) & (M-1)) | ((std::popcount(v) & 1) ^ o.parity);
        }
        return words;
    }
    vector<Orbit> orbits;
    vector<vector<Word>> pattern;
    Search(int order, double threshold, bool allowConstants):n(order),M(1u<<order),values(M),pattern(n+2) {
        if(n<2 || n>30 || n%2) throw std::runtime_error("choose an even order from 2 to 30");
        int low=n/2, high=n-low;
        vector<double> real_lo(1u<<low),real_hi(1u<<high),im_lo(1u<<low),im_hi(1u<<high);
        auto fill=[&](vector<double>& re,vector<double>& im,int drop){
            for(unsigned x=1;x<re.size();x++){
                int j=n-drop-std::countr_zero(x);auto y=x&(x-1);
                double angle=j*std::acos(-1.)*(1.-1./(n+1));
                re[x]=re[y]+std::cos(angle);im[x]=im[y]+std::sin(angle);
            }
        };
        fill(real_lo,im_lo,0);fill(real_hi,im_hi,low);
        for(Word i=0;i<M;i++){
            unsigned a=i>>low,b=i&((1u<<low)-1);
            double score=im_lo[b]+im_hi[a], t=threshold;
            if(t<0){
                double real=real_lo[b]+real_hi[a];
                double radius=std::hypot(std::max(std::abs(real),std::abs(real+1.)),score);
                t=radius*std::sin(-threshold*std::acos(-1.)/(n+1))+1e-7;
            }
            values[i]=(score>t)-(score< -t);
        }
        values[0]=values[M-1]=allowConstants ? 1 : -1;
        for(int d=3;d<=n+1;d+=2) {
            Word p=0;
            for(int i=1;i<d;i+=2)p|=1u<<i;
            vector<Word> phases(d);
            for(int j=0;j<d;j++) {
                phases[(j*((d+1)/2))%d]=p;
                p=(p>>1)|((p&1)<<(d-1));
            }
            pattern[d]=phases;
        }
        vector<bool> seen(M);
        orbits.reserve(2*M/(n+1) + M/256);
        for(int parity=0;parity<=1;parity++){
            std::fill(seen.begin(),seen.end(),false);
            for(Word i=0;i<M;i++)if(!seen[i]){
                unsigned d=0; Word v=i;
                do {
                    seen[v]=true; ++d;
                    v=((v<<1)&(M-1)) | ((std::popcount(v)&1)^parity);
                }while(v!=i);
                if(d>1)orbits.push_back({i,(1u<<d)-1,d,static_cast<unsigned>(parity)});
            }
        }
    }
    void propagate(){
        bool dirty=true;
        while(dirty){
            dirty=false;
            for(auto &o:orbits){
                if(!o.possible)continue;
                auto vs=orbit_words(o); unsigned d=o.len;
                Word on=0,off=0;
                for(unsigned j=0;j<d;j++){
                    if(values[vs[j]]==1)on|=1u<<j;
                    if(values[vs[j]]==-1)off|=1u<<j;
                }
                Word keep=0,uni=0,inter=(1u<<d)-1;
                for(Word q=o.possible;q;q&=q-1){
                    int idx=std::countr_zero(q);Word p=pattern[d][idx];
                    if((p&on)!=on || (p&off))continue;
                    keep|=1u<<idx;uni|=p;inter&=p;
                }
                if(!keep)throw std::runtime_error("guidance infeasible by arc consistency");
                Word forced=(~(uni^inter))&((1u<<d)-1);
                for(Word q=forced&~(on|off);q;q&=q-1){
                    int j=std::countr_zero(q);values[vs[j]]=inter&(1u<<j)?1:-1;dirty=true;
                }
                o.possible=std::has_single_bit(keep)?0:keep;
            }
        }
    }
    void half(Cnf &cnf,const Orbit &o,const OrbitWords &vs,Word domain,int guard) const {
        int d=o.len, best=-1,start=0;
        for(int k=0;k<d;k++)if(domain&(1u<<k)){
            int gap=1;
            while(!(domain&(1u<<((k-gap+d)%d))))++gap;
            if(gap>best){best=gap;start=k;}
        }
        if(best<(d+1)/2)throw std::runtime_error("phase domain outer arc too long");
        vector<Word> seq;
        for(int i=0;i<d;i++){int k=(start+i)%d;if(domain&(1u<<k))seq.push_back(pattern[d][k]);}
        vector<int> th(seq.size());
        for(int i=0;i<d;i++){
            int x=id(vs[i]);
            if(x==0 || x==std::abs(guard))continue;
            Word bit=1u<<i;
            unsigned j=1;
            while(j<seq.size() && (seq[j]&bit)==(seq[0]&bit))++j;
            if(j==seq.size()){
                if(!guard)throw std::runtime_error("unpropagated fixed phase");
                cnf.imply(guard,(seq[0]&bit)?x:-x,0);
                continue;
            }
            bool b=seq[j]&bit;
            for(unsigned k=j+1;k<seq.size();++k)
                if(bool(seq[k]&bit)!=b)throw std::runtime_error("phase not monotone");
            int lit=b?x:-x;
            if(th[j]){
                cnf.equivalent(lit,th[j],guard);
            }else th[j]=lit;
        }
        for(unsigned j=1;j<seq.size();j++)if(!th[j])throw std::runtime_error("missing threshold");
        for(unsigned j=2;j<seq.size();j++)cnf.imply(th[j],th[j-1],guard);
    }
    void emit(const char *outfile, const char *mapfile){
        int vars=0;
        ranks.resize((M+63)/64);
        free_mask.resize(ranks.size());
        for(Word i=0;i<M;i++){
            if(i%64==0)ranks[i>>6]=vars;
            if(!values[i]){free_mask[i>>6]|=uint64_t(1)<<(i%64);++vars;}
        }
        Cnf cnf(vars);int anchored=0,free=0, compact=0;
        for(int pass=0;pass<2;pass++){
        anchored=free=0;
        for(auto o:orbits){
            if(!o.possible)continue;
            auto vs = orbit_words(o);
            bool pinned=false;for(unsigned i=0;i<o.len;i++)pinned|=values[vs[i]]!=0;
            if(pinned){half(cnf,o,vs,o.possible,0);++anchored;continue;}
            Word yes=0;
            for(unsigned i=0;i<o.len;i++)if(pattern[o.len][i]&1)yes|=1u<<i;
            int guard=id(vs[0]);
            half(cnf,o,vs,yes&o.possible,guard);half(cnf,o,vs,~yes&o.possible,-guard);
            ++free;
        }
        if(pass==0)compact=cnf.prepare(outfile,mapfile);
        }
        cnf.finish(compact);
        std::ofstream output(mapfile,std::ios::binary);
        output.write((char*)values.data(),M);
        std::cout<<"free words "<<vars<<", compressed "<<compact<<", anchored phase domains "<<anchored
                 <<", free domains "<<free<<", clauses "<<cnf.clauses<<std::endl;
    }
};
int main(int argc,char**argv){
    if(argc!=5 && argc!=6){std::cerr<<"order cutoff output.cnf map.bin [--loops-retained]\n";return 1;}
    if (argc == 6 && std::string(argv[5]) != "--loops-retained") {
        std::cerr << "Unknown loop convention\n";
        return 1;
    }
    const int order = std::atoi(argv[1]);
    if (order < 2 || order > 30 || order % 2) {
        std::cerr << "Choose an even order from 2 through 30\n";
        return 1;
    }
    Search s(order, std::atof(argv[2]), argc == 5);
    s.propagate();s.emit(argv[3],argv[4]);
}
