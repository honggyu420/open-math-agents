// Reuses the gap-tuple enumeration and endpoint demand lists from the compact CNF.
#define SKELETON_ENUMERATION_ONLY
#include "compact_skeleton_cnf.cpp"
#include <limits>
#include <numeric>

using Index = uint32_t;
constexpr Index absent = std::numeric_limits<Index>::max();

struct PivotSolver {
    std::string tie_rule, position;
    std::vector<Index> phase_literal, additional_zeros, offsets, arcs, cursor, component;
    Index pair_variables=0, literal_count=0;

    void make_pairs() {
        phase_literal.assign(phases+1,absent);
        for (const auto& g:pure) {
            const int k=g.size(), first=first_phase.at(g);
            int largest=std::numeric_limits<int>::min(), site=0;
            std::vector<int> maxima;
            for (int i=0; i<k; ++i) {
                int score=0;
                if (tie_rule=="affine") score=k*site-i*m;
                else for (int j=0; j<k; ++j) score+=(j%2?-1:1)*g[(i+j)%k];
                site+=g[i];
                if (score>largest) {largest=score; maxima.clear();}
                if (score==largest) maxima.push_back(i);
            }
            int representative=maxima.front();
            auto rooted=[&](int i){return g.substr(i)+g.substr(0,i);};
            for (int i:maxima) {
                if (tie_rule=="max" ? rooted(i)>rooted(representative)
                                    : rooted(i)<rooted(representative)) representative=i;
            }
            const int shift=position=="next";
            const int pivot=(representative+shift)%k;
            for (int j=1; j<k; ++j) {
                phase_literal[first+(pivot+j)%k]=2*(pair_variables+(j-1)/2)+(j%2);
            }
            pair_variables+=(k-1)/2;
            auto pin=[&](int j) {
                Index lit=phase_literal[first+j%k];
                if (lit!=absent) additional_zeros.push_back(lit);
            };
            if (tie_rule=="all") {
                for (int i:maxima) {
                    pin(i+shift);
                    if (position=="both") pin(i+1);
                }
            } else if (position=="both") pin(representative+1);
        }
        literal_count=2*(pair_variables+variables-phases);
        offsets.assign(literal_count+1,0);
    }

    // A conflict forbids selecting both literals. Its two implications also
    // give the reverse graph through simultaneous complementation.
    template<bool store> void conflict(Index a, Index b) {
        if (a==absent || b==absent || (a^1)==b) return;
        if constexpr (store) {
            arcs[cursor[a]++]=b^1;
            arcs[cursor[b]++]=a^1;
        } else {++offsets[a+1]; ++offsets[b+1];}
    }

    template<bool store> void visit_implications() {
        for (Index lit:additional_zeros) conflict<store>(lit,lit);
        for (const auto& g:pure) {
            int v=first_phase.at(g),k=g.size();
            for(int j=0; j<k; ++j)
                conflict<store>(phase_literal[v+j],phase_literal[v+(j+1)%k]);
        }
        Index next=pair_variables;
        shapes(true,[&](const Gaps& g) {
            auto sides=requirements(g);
            if(g[0]<=6) {
                for(int a:sides.zero) for(int b:sides.one)
                    conflict<store>(phase_literal[a],phase_literal[b]);
            } else {
                Index endpoint=2*next++;
                for(int a:sides.zero) conflict<store>(phase_literal[a],endpoint);
                for(int b:sides.one) conflict<store>(phase_literal[b],endpoint^1);
            }
        });
        if (2*next!=literal_count) throw std::logic_error("endpoint variable count");
    }

    void build_graph() {
        make_pairs();
        visit_implications<false>();
        std::partial_sum(offsets.begin(),offsets.end(),offsets.begin());
        arcs.resize(offsets.back());
        cursor=offsets;
        visit_implications<true>();
        std::vector<Index>().swap(cursor);
        std::cerr<<m<<": "<<literal_count<<" literals, "<<arcs.size()<<" implications\n";
    }

    bool solve(bool finish_components=false) {
        bool feasible=true;
        std::vector<uint8_t> seen(literal_count);
        std::vector<Index> finish;
        finish.reserve(literal_count);
        std::vector<std::pair<Index,Index>> stack;
        for (Index root=0; root<literal_count; ++root) {
            if (seen[root]) continue;
            seen[root]=1;
            stack.emplace_back(root,offsets[root]);
            while (!stack.empty()) {
                Index node=stack.back().first;
                Index& arc=stack.back().second;
                if (arc==offsets[node+1]) {
                    finish.push_back(node); stack.pop_back(); continue;
                }
                Index child=arcs[arc++];
                if (!seen[child]) {
                    seen[child]=1;
                    stack.emplace_back(child,offsets[child]);
                }
            }
        }
        std::vector<std::pair<Index,Index>>().swap(stack);
        std::vector<uint8_t>().swap(seen);
        std::vector<Index> pending;
        component.assign(literal_count,absent);
        Index next=0;
        for (auto it=finish.rbegin(); it!=finish.rend(); ++it) {
            if (component[*it]!=absent) continue;
            component[*it]=next;
            pending.push_back(*it);
            while (!pending.empty()) {
                Index node=pending.back();
                pending.pop_back();
                if (component[node^1]==next) {
                    feasible=false;
                    if (!finish_components) return false;
                }
                Index opposite=node^1;
                for (Index j=offsets[opposite];j<offsets[opposite+1];++j) {
                    Index child=arcs[j]^1;
                    if (component[child]==absent) {
                        component[child]=next;
                        pending.push_back(child);
                    }
                }
            }
            ++next;
        }
        return feasible;
    }

    void report_components() const {
        struct Summary {Index size=0, opposite=0, layers=0;};
        const Index count=*std::max_element(component.begin(),component.end())+1;
        std::vector<Summary> summary(count);
        for (Index i=0;i<literal_count;++i) {
            auto& info=summary[component[i]];
            ++info.size;
            info.opposite=component[i^1];
        }
        for (const auto& g:pure) {
            int v=first_phase.at(g), k=g.size();
            for (int j=0;j<k;++j) {
                Index literal=phase_literal[v+j];
                if (literal!=absent) summary[component[literal]].layers |= Index(1)<<k;
            }
        }
        Index pairs=0,nontrivial=0,mixed=0,contradictory=0,largest=0;
        for (Index c=0;c<count;++c) {
            const auto& info=summary[c];
            if (c>info.opposite) continue;
            if (c==info.opposite) {
                ++contradictory;
                std::cout<<"contradictory SCC, size "<<info.size<<", pure sizes";
                for (int k=1;k<=m/3;k+=2) if ((info.layers>>k)&1) std::cout<<" "<<k;
                std::cout<<"\n";
            } else {
                ++pairs;
                nontrivial+=info.size>1;
                mixed+=(info.layers&(info.layers-1))!=0;
                largest=std::max(largest,info.size);
            }
        }
        std::cout<<"complementary pairs "<<pairs<<", nontrivial "<<nontrivial
                 <<", multiple pure sizes "<<mixed<<", largest side "<<largest
                 <<", self-complementary components "<<contradictory<<"\n";
    }

    bool selected(int phase) const {
        Index lit=phase_literal[phase];
        return lit!=absent && component[lit]>component[lit^1];
    }

    void write_ranks(const char* path) const {
        std::ofstream file(path,std::ios::binary);
        for (const auto& g:pure) {
            int v=first_phase.at(g),k=g.size(),rank=-1;
            for (int j=0;j<k;++j) {
                bool a=selected(v+j), b=selected(v+(j+1)%k);
                if(a&&b) throw std::logic_error("adjacent selected phases");
                if(!a&&!b) {
                    if(rank>=0) throw std::logic_error("two defects");
                    rank=j;
                }
            }
            if(rank<0) throw std::logic_error("missing defect");
            file.put(rank);
        }
        shapes(true,[&](const Gaps& g) {
            auto sides=requirements(g);
            bool zero=false,one=false;
            for (int a:sides.zero) zero|=selected(a);
            for (int b:sides.one) one|=selected(b);
            if (zero&&one) throw std::logic_error("conflicting endpoint demands");
            file.put(one);
        });
        if (!file) throw std::runtime_error("writing ranks failed");
    }
};

int main(int argc,char** argv) {
    try {
        if (argc!=4 && argc!=5)
            throw std::runtime_error("usage: pivots M min|max|all|affine pivot|next|both [rank-file|--components]");
        m=std::stoi(argv[1]);
        if(m<5 || m>67 || m%2==0) throw std::runtime_error("prime 5..67 required");
        for(int p=3; p*p<=m; ++p) if (m%p==0) throw std::runtime_error("prime required");
        PivotSolver solver;
        solver.tie_rule=argv[2];solver.position=argv[3];
        if (solver.tie_rule!="min" && solver.tie_rule!="max" && solver.tie_rule!="all" && solver.tie_rule!="affine")
            throw std::runtime_error("unknown tie rule");
        if (solver.position!="pivot" && solver.position!="next" && solver.position!="both")
            throw std::runtime_error("unknown pin position");
        initialize(nullptr);
        solver.build_graph();
        const bool diagnostics=argc==5 && std::string(argv[4])=="--components";
        const bool feasible=solver.solve(diagnostics);
        if (diagnostics) solver.report_components();
        if (!feasible) {std::cout<<"UNSAT\n";return 20;}
        if (argc==5 && !diagnostics) solver.write_ranks(argv[4]);
        std::cout<<"SAT\n";
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
