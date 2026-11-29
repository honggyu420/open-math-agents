// Compact solver for the constrained odd cycles in check_repeated_first_ring.py.
// Compile with c++ -O3 -std=c++20 first_ring_2sat.cpp -o first_ring_2sat
// and run python3 check_repeated_first_ring.py --native ./first_ring_2sat 33.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <limits>
#include <stdexcept>
#include <utility>
#include <vector>
using U = std::uint32_t;
using W = std::uint64_t;
using namespace std;

static W read64() {
    unsigned char x[8];
    if (!cin.read(reinterpret_cast<char*>(x), 8)) throw runtime_error("truncated input");
    W v = 0;
    for (int j=0; j<8; ++j) v |= W(x[j]) << (8*j);
    return v;
}

template<class T> void unique_sorted(vector<T>& a) {
    sort(a.begin(),a.end());
    a.erase(unique(a.begin(),a.end()),a.end());
}

struct Graph {
    vector<pair<U,U>> clauses;
    vector<U> offsets, adjacency;
    void imply(U a, U b) { clauses.push_back({a,b}); }
    void assemble(U n) {
        if (2*W(clauses.size()) >= numeric_limits<U>::max()) throw runtime_error("too many edges");
        offsets.assign(n+1,0);
        for (auto [a,b]:clauses) { ++offsets[a+1]; ++offsets[(b^1)+1]; }
        for (U v=0; v<n; ++v) offsets[v+1] += offsets[v];
        auto write = offsets;
        adjacency.resize(offsets[n]);
        for (auto [a,b]:clauses) { adjacency[write[a]++] = b; adjacency[write[b^1]++] = a^1; }
        vector<pair<U,U>>().swap(clauses);
    }
    // The reverse implication graph is recovered by complementing both literals.
    vector<unsigned char> assignment(U& conflict) const {
        const U n=offsets.size()-1;
        vector<unsigned char> seen(n,0), answer(n/2,0);
        vector<U> order; order.reserve(n);
        vector<pair<U,U>> dfs;
        for (U v=0; v<n; ++v) if (!seen[v]) {
            seen[v]=1; dfs.push_back({v,offsets[v]});
            while (!dfs.empty()) {
                auto& [u,at]=dfs.back();
                if (at==offsets[u+1]) { order.push_back(u); dfs.pop_back(); }
                else {
                    U z=adjacency[at++];
                    if (!seen[z]) { seen[z]=1; dfs.push_back({z,offsets[z]}); }
                }
            }
        }
        vector<pair<U,U>>().swap(dfs);
        const U none=numeric_limits<U>::max();
        vector<U> component(n,none), stack;
        U next=0;
        for (auto it=order.rbegin(); it!=order.rend(); ++it) if (component[*it]==none) {
            component[*it]=next; stack.push_back(*it);
            while (!stack.empty()) {
                U opposite=stack.back()^1; stack.pop_back();
                for (U i=offsets[opposite]; i<offsets[opposite+1]; ++i) {
                    U w=adjacency[i]^1;
                    if (component[w]==none) { component[w]=next; stack.push_back(w); }
                }
            }
            ++next;
        }
        for (U k=0;k<n/2;++k) {
            if (component[2*k]==component[2*k+1]) { conflict=2*k; return {}; }
            answer[k]=component[2*k]<component[2*k+1];
        }
        return answer;
    }
};

#include "frontier_preference.hpp"

static vector<U> trace(U v, const vector<U>& parent) {
    vector<U> path{v};
    while(parent[v]!=v) { v=parent[v]; path.push_back(v); }
    reverse(path.begin(),path.end()); return path;
}

static vector<U> implication_path(const Graph& g, U from, U to) {
    const U none=numeric_limits<U>::max();
    vector<U> parent(g.offsets.size()-1,none), queue{from}; parent[from]=from;
    for(size_t at=0;at<queue.size();++at) {
        U v=queue[at];
        for(U i=g.offsets[v];i<g.offsets[v+1];++i) {
            U z=g.adjacency[i]; if(parent[z]!=none)continue;
            parent[z]=v; if(z==to)return trace(z,parent); queue.push_back(z);
        }
    }
    throw runtime_error("contradictory path missing");
}

static void write_conflict(const Graph& g, const vector<signed char>& fixed,
                           const vector<U>& words, U conflict, const char* name) {
    const U none=numeric_limits<U>::max();
    vector<vector<U>> paths;
    const char* kind="cycle";
    {
        vector<U> parent(g.offsets.size()-1,none), queue;
        for(U k=0;k<fixed.size();++k)if(fixed[k]>=0) {
            U literal=2*k+fixed[k]; parent[literal]=literal; queue.push_back(literal);
        }
        for (size_t at=0;at<queue.size() && paths.empty();++at) {
            U v=queue[at];
            for(U i=g.offsets[v];i<g.offsets[v+1];++i) {
                U z=g.adjacency[i]; if(parent[z]!=none)continue;
                parent[z]=v;
                if(parent[z^1]!=none) { paths={trace(z,parent),trace(z^1,parent)};kind="pins";break; }
                queue.push_back(z);
            }
        }
    }
    if(paths.empty())paths={implication_path(g,conflict,conflict^1),implication_path(g,conflict^1,conflict)};
    ofstream stream(name); if(!stream)throw runtime_error("cannot open proof output");
    stream<<kind<<'\n';
    for(const auto& path:paths) {
        for(U v:path)stream<<2*W(words[v/2])+(v&1)<<' ';stream<<'\n';
    }
}

int main(int argc, char** argv) {
    try {
        const char* conflict_path=nullptr;
        const char* selected_path=nullptr;
        bool ordered=false;
        const char* prefer_seed=nullptr;
        for(int i=1;i<argc;++i) {
            if(string(argv[i])=="--write-selected" && i+1<argc && !selected_path) selected_path=argv[++i];
            else if(string(argv[i])=="--prefer-descent" && i+1<argc && !prefer_seed)prefer_seed=argv[++i];
            else if(string(argv[i])=="--ordered") ordered=true;
            else if(!conflict_path && string(argv[i])!="--write-selected" && string(argv[i])!="--prefer-descent") conflict_path=argv[i];
            else throw runtime_error("expected [conflict-output] [--write-selected path] [--ordered] [--prefer-descent bitmap]");
        }
        int m=read64(); W pin_count=read64(), repeated_count=read64();
        if (m<3 || m>33 || !(m%2)) throw runtime_error("native solver supports odd m <= 33");
        W mask=(W(1)<<m)-1; U word_mask=mask>>1;
        auto rotate=[&](W x){return ((x<<1)&mask)|(x>>(m-1));};
        auto canon=[&](W x){W best=x;for(int i=1;i<m;++i){x=rotate(x);best=min(best,x);}return best;};
        vector<W> pins(pin_count), repeated(repeated_count), touched;
        for (auto& x:pins) x=read64();
        for (auto& x:repeated) x=read64();
        if (!is_sorted(pins.begin(),pins.end()) || !is_sorted(repeated.begin(),repeated.end()))
            throw runtime_error("input must be sorted");
        vector<U> words;
        for(W v:pins) {
            words.push_back(v>>1);
            for (U b=0;b<2;++b) {
                W neck=canon((v&~W(1))+b);
                if (!binary_search(repeated.begin(),repeated.end(),neck)) touched.push_back(neck);
            }
        }
        unique_sorted(touched);
        words.reserve(words.size()+m*touched.size());
        for(W neck:touched) for(int j=0;j<m;++j) { words.push_back(neck>>1); neck=rotate(neck); }
        unique_sorted(words);
        if (words.size()>=(W(1)<<31)-1) throw runtime_error("too many word labels");
        const U absent=numeric_limits<U>::max();
        auto lookup=[&](U w)->U { auto it=lower_bound(words.begin(),words.end(),w);
            return it==words.end() || *it!=w ? absent : U(it-words.begin()); };
        vector<signed char> fixed(words.size(),-1);
        Graph g;
        auto is_ordered_member=[](U w) {
            // 00, 01, 11 at every aligned pair, except 0*1* with odd weight.
            return (((w>>1)&~w&0x55555555U)==0) &&
                   !((w&(w+1U))==0 && std::popcount(w)%2);
        };
        auto ordered_pin=[&](U w) {
            if(is_ordered_member(w))return 1;
            for(U y:{U((w<<1)&word_mask),U(((w<<1)&word_mask)|1U),
                     w>>1,U((w>>1)|(1U<<(m-2)))})
                if(y!=w && is_ordered_member(y))return 0;
            return -1;
        };
        if(ordered)for(U k=0;k<words.size();++k) {
            int b=ordered_pin(words[k]);
            if(b>=0)g.imply(2*k+(1-b),2*k+b);
        }
        for(W v:pins) { U k=lookup(v>>1),b=v&1; fixed[k]=b; g.imply(2*k+(1-b),2*k+b); }
        for(W neck:touched) {
            U ids[33]; int anchor=-1;
            for(int i=0;i<m;++i) { ids[i]=lookup(neck>>1); neck=rotate(neck); if(fixed[ids[i]]>=0)anchor=i; }
            if(anchor<0)throw runtime_error("missing anchor");
            int bit=fixed[ids[anchor]];
            for(int j=0;j<m;++j) {
                U u=ids[(anchor+j)%m],v=ids[(anchor+j+1)%m];
                g.imply(2*u+(1^bit^(j&1)),2*v+(1^bit^((j+1)&1)));
            }
        }
        for(U k=0;k<words.size();++k) for(U b=0;b<2;++b) {
            U next=((words[k]<<1)&word_mask)|b;
            if(next==words[k])continue;
            U v=lookup(next); if(v!=absent)g.imply(2*k+1,2*v);
        }
        g.assemble(2*words.size());
        U conflict=0;
        auto bits=g.assignment(conflict);
        if(prefer_seed && m!=33)throw runtime_error("descent preference requires order 32");
        if(prefer_seed && !bits.empty())choose_with_descent_seed(g,words,fixed,ordered_pin,ordered,prefer_seed,bits);
        cout<<"m="<<m<<", "<<touched.size()<<" primitive neighbors, "<<words.size()<<" distinct words, ";
        if(bits.empty() && !words.empty()) { cout<<"no simultaneous sharp extension\n";
            if(conflict_path)write_conflict(g,fixed,words,conflict,conflict_path);
            return 0; }
        size_t sum=0;
        for(U k=0;k<words.size();++k) {
            if(fixed[k]>=0 && fixed[k]!=bits[k])throw runtime_error("changed pin");
            if(ordered && ordered_pin(words[k])>=0 && ordered_pin(words[k])!=bits[k])
                throw runtime_error("violated an ordered-word choice");
            if(!bits[k])continue;
            ++sum;
            for (U b=0;b<2;++b) {
                U next=((words[k]<<1)&word_mask)|b; U v=lookup(next);
                if(next!=words[k] && v!=absent && bits[v])throw runtime_error("selected shift neighbors");
            }
        }
        for(W neck:touched) {
            int count=0;for(int j=0;j<m;++j){count+=bits[lookup(neck>>1)];neck=rotate(neck);}
            if(count!=(m-1)/2)throw runtime_error("bad primitive necklace count");
        }
        if(selected_path) {
            ofstream output(selected_path,ios::binary);
            if(!output)throw runtime_error("could not open selected-word output");
            for(U k=0;k<words.size();++k)if(bits[k]) {
                const U word=words[k];
                unsigned char bytes[4];
                for(int j=0;j<4;++j)bytes[j]=static_cast<unsigned char>(word>>(8*j));
                output.write(reinterpret_cast<const char*>(bytes),4);
            }
            if(!output)throw runtime_error("could not write selected words");
        }
        cout<<"simultaneous sharp extension, "<<sum<<" selected\n";
    } catch(const exception& e) { cerr<<e.what()<<'\n';return 1; }
}
