// Standalone C++17 generator for the phase formulation in skeleton-phase-conflicts.md.
// emit M [seed-ranks] writes DIMACS to stdout. pack M model output [seed-ranks]
// decodes a SAT assignment as the rank stream read by prime_skeleton_sat.cpp.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Gaps = std::string; // One small positive byte per clockwise gap.
int m;
std::unordered_map<Gaps,int> first_phase;
std::vector<Gaps> pure;
std::vector<int8_t> sign;
int phases = 0, variables = 0;
long long clauses = 0;

int canonical_start(const Gaps& g) {
    int begin = 0, k = g.size();
    for (int candidate=1; candidate<k; ++candidate) {
        for (int j=0; j<k; ++j) {
            int difference = g[(candidate+j)%k] - g[(begin+j)%k];
            if (difference) { if (difference<0) begin=candidate; break; }
        }
    }
    return begin;
}

template<class Visit>
void generate(Gaps& g, int at, int extra, Visit& visit) {
    if (at+1==int(g.size())) { g[at]+=2*extra; visit(g); g[at]-=2*extra; return; }
    for (int i=0; i<=extra; ++i) {
        g[at]+=2*i; generate(g,at+1,extra-i,visit); g[at]-=2*i;
    }
}
template<class Visit>
void shapes(bool one_even, Visit visit) {
    for (int k=one_even?2:1; 3*k-int(one_even)<=m; k+=2) {
        Gaps g(k,3); if (one_even) --g[0];
        generate(g,0,(m-3*k+int(one_even))/2,visit);
    }
}

int phase_at_first_mark(const Gaps& rooted) {
    const int start=canonical_start(rooted), k=rooted.size();
    Gaps key=rooted.substr(start)+rooted.substr(0,start);
    return first_phase.at(key)+(k-start)%k;
}

struct Sides {std::vector<int> zero,one;};
Sides requirements(const Gaps& g) {
    const int e=g[0];
    Gaps a=g.substr(1); a.back()+=e;
    Gaps b=g.substr(2); b+=char(e+g[1]);
    Sides sides{{phase_at_first_mark(a)},{phase_at_first_mark(b)}};
    const Gaps outside=g.substr(1);
    for (int first=3; first<=e-3; first+=2) {
        const int second=e-first;
        sides.zero.push_back(phase_at_first_mark(outside+char(first)+char(second)));
        sides.one.push_back(phase_at_first_mark(char(second)+outside+char(first)));
    }
    return sides;
}

void initialize(const char* seed) {
    shapes(false,[](const Gaps& g){
        if (canonical_start(g)!=0) return;
        first_phase.emplace(g,phases+1); pure.push_back(g); phases+=g.size();
        clauses += g.size()==1 ? 1 : 2*g.size()-2;
    });
    variables=phases;
    shapes(true,[](const Gaps& g){
        int width=std::max(1,g[0]/2-1);
        if (width<=2) clauses+=width*width; else {++variables; clauses+=2*width;}
    });
    sign.assign(variables+1,1);
    if (!seed) return;
    std::ifstream file(seed,std::ios::binary);
    for (const auto& g:pure) {
        int r=file.get(), k=g.size(), v=first_phase.at(g);
        if (r<0 || r>=k) throw std::runtime_error("invalid pure ranks in seed");
        for (int j=0; j<k; ++j) sign[v+j]=((r+k-j)%k)%2 ? 1 : -1;
    }
    int y=phases;
    shapes(true,[&](const Gaps& g){
        if (g[0]<=6) return;
        Sides s=requirements(g);
        int zero=0,one=0;
        for(int p:s.zero) zero+=sign[p]>0;
        for(int p:s.one) one+=sign[p]>0;
        sign[++y]=one>zero?1:-1;
    });
}

int lit(int literal){ return literal*sign[std::abs(literal)]; }
void binary(int a,int b){ std::printf("%d %d 0\n",lit(a),lit(b)); }
void emit() {
    std::printf("p cnf %d %lld\n",variables,clauses);
    for (const auto& g:pure) {
        int k=g.size(), v=first_phase.at(g);
        if (k==1) {std::printf("%d 0\n",lit(-v)); continue;}
        for(int j=0;j<k;++j) binary(-v-j,-v-(j+1)%k);
        for(int j=1;j<k-1;++j)
            std::printf("%d %d %d 0\n",lit(j%2?v:-v),lit(v+j),lit(v+j+1));
    }
    int y=phases;
    shapes(true,[&](const Gaps& g){
        auto s=requirements(g);
        if (s.zero.size()<=2) {
            for(int p:s.zero) for(int q:s.one) binary(-p,-q);
        } else {
            ++y; for(int p:s.zero) binary(-y,-p); for(int q:s.one) binary(y,-q);
        }
    });
    if (std::ferror(stdout)) throw std::runtime_error("writing DIMACS failed");
}

void pack(const char* model_path,const char* output_path) {
    std::ifstream file(model_path);
    std::vector<bool> active(phases+1);
    std::string line; bool sat=false;
    while(std::getline(file,line)) {
        if(line=="s SATISFIABLE") sat=true;
        if(line.rfind("v ",0)!=0) continue;
        std::istringstream stream(line.substr(2));int x;
        while(stream>>x) if(x && std::abs(x)<=phases) active[std::abs(x)]=lit(x)>0;
    }
    if (!sat) throw std::runtime_error("model has no SAT result");
    std::vector<unsigned char> ranks;
    for(const auto& g:pure) {
        const int k=g.size(),v=first_phase.at(g);
        int r=-1;
        for(int j=0;j<k;++j) {
            bool x=active[v+j],y=active[v+(j+1)%k];
            if (x&&y) throw std::runtime_error("adjacent active phases");
            if (!x&&!y) {
                if(r>=0) throw std::runtime_error("two phase defects");
                r=j;
            }
        }
        if(r<0) throw std::runtime_error("missing phase defect");
        ranks.push_back(r);
    }
    shapes(true,[&](const Gaps& g){
        auto s=requirements(g);bool zero=false,one=false;
        for(int p:s.zero) zero|=active[p];
        for(int p:s.one) one|=active[p];
        if(zero&&one) throw std::runtime_error("incompatible endpoint demands");
        ranks.push_back(one);
    });
    std::ofstream out(output_path,std::ios::binary);
    out.write(reinterpret_cast<const char*>(ranks.data()),ranks.size());
    if(!out) throw std::runtime_error("writing ranks failed");
}

#ifndef SKELETON_ENUMERATION_ONLY
int main(int argc,char**argv) {
    try {
        if(argc<3) throw std::runtime_error("emit M [seed] | pack M model ranks [seed]");
        std::string mode=argv[1]; m=std::stoi(argv[2]);
        if(m<5 || m>61 || m%2==0) throw std::runtime_error("requires prime 5..61");
        for(int p=3;p*p<=m;p+=2) if(m%p==0) throw std::runtime_error("prime required");
        if(mode=="emit" && (argc==3||argc==4)) {initialize(argc==4?argv[3]:nullptr);emit();}
        else if(mode=="pack" && (argc==5||argc==6)) {
            initialize(argc==6?argv[5]:nullptr);pack(argv[3],argv[4]);
        } else throw std::runtime_error("emit M [seed] | pack M model ranks [seed]");
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n'; return 1;}
}
#endif
