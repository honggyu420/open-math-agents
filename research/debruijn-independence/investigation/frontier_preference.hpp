// Include after the native 2-SAT implication graph definition.
#pragma once
#include "frontier_seed.hpp"

template<class OrderedPin>
static void choose_with_descent_seed(const Graph& g, const std::vector<U>& words,
                                     const std::vector<signed char>& fixed,
                                     OrderedPin ordered_pin, bool ordered, const char* path,
                                     std::vector<unsigned char>& bits) {
    FrontierSeed seed(path);
    std::vector<unsigned char> assigned(2*words.size(),0);
    std::vector<U> visited;
    auto assign=[&](U literal) {
        if(assigned[literal])return true;
        if(assigned[literal^1])return false;
        visited.clear();
        assigned[literal]=1;visited.push_back(literal);
        for(size_t i=0;i<visited.size();++i) {
            U v=visited[i];
            for(U edge=g.offsets[v];edge<g.offsets[v+1];++edge) {
                U next=g.adjacency[edge];
                if(assigned[next^1]) {
                    for(U previous:visited)assigned[previous]=0;
                    return false;
                }
                if(!assigned[next]) { assigned[next]=1;visited.push_back(next); }
            }
        }
        return true;
    };
    for(U i=0;i<words.size();++i) {
        int b=fixed[i];
        if(b<0 && ordered)b=ordered_pin(words[i]);
        if(b>=0 && !assign(2*i+b))throw std::runtime_error("inconsistent required literal");
    }
    // Everything reached so far is true in every solution. No preference
    // has yet been applied. Count the forced departures from the old set.
    size_t pinned=0,changes=0,additions=0;
    std::vector<U> forced_neighbors;
    for(U i=0;i<words.size();++i)if(assigned[2*i] || assigned[2*i+1]) {
        ++pinned;
        bool member=assigned[2*i+1];
        if(member==seed.has(words[i]))continue;
        ++changes;
        if(member) {
            ++additions;
            U w=words[i];
            for(U y:{w<<1,(w<<1)|1U,w>>1,(w>>1)|(1U<<31)})
                if(y!=w && seed.has(y))forced_neighbors.push_back(y);
        }
    }
    unique_sorted(forced_neighbors);
    size_t outside=0;
    for(U w:forced_neighbors)outside+=!std::binary_search(words.begin(),words.end(),w);
    std::cout<<"logically forced words "<<pinned<<", seed changes "<<changes
             <<", including additions "<<additions<<", forced neighboring removals "
             <<forced_neighbors.size()<<", outside first ring "<<outside<<"\n";
    // First try to retain every still-undecided member of the old set.
    // A trial closes its implications; an unsuccessful trial is rolled back.
    for(int pass=1;pass>=0;--pass)for(U i=0;i<words.size();++i)
        if(!assigned[2*i] && !assigned[2*i+1] && int(seed.has(words[i]))==pass) {
            U literal=2*i+pass;
            if(!assign(literal) && !assign(literal^1))
                throw std::runtime_error("could not extend consistent choices");
        }
    for(U i=0;i<words.size();++i)bits[i]=assigned[2*i+1];
}
