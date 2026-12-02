/* Direct five-layer certificate for the all-median triple rule. */
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>

using Sites = std::vector<int>;
constexpr int m = 1000003;

int distance(int a, int b) { return (m+b-a)%m; }
int parity(int a, int b) { return distance(a,b)%2; }

int triple(const Sites& s) {
    int odd=0, after=0, winner=0;
    for (int i=0;i<3;++i) {
        if (parity(s[i],s[(i+1)%3])) { ++odd; after=(i+1)%3; }
        if (3*s[i]-i*m > 3*s[winner]-winner*m) winner=i;
    }
    return s[odd==1 ? (after+1)%3 : winner];
}

template<typename Lower>
Sites candidates(const Sites& s, Lower lower) {
    Sites winners=s;
    for (int j:s) {
        Sites child;
        for (int v:s) if (j!=v) child.push_back(v);
        const int forecast=parity(j,lower(child));
        winners.erase(std::remove_if(winners.begin(),winners.end(),[&](int a){
            return a!=j && parity(j,a)!=forecast;
        }),winners.end());
    }
    return winners;
}

int four(const Sites& s) {
    const Sites options=candidates(s,triple);
    if (options.size()==1) return options[0];
    if (options.size()!=2) throw std::runtime_error("invalid fourth domain");
    int a=options[0],b=options[1];
    if (parity(a,b)) std::swap(a,b);
    int odd=0;
    for (int i=0;i<4;++i) odd+=parity(s[i],s[(i+1)%4]);
    if (odd==1) return a;
    std::array<std::pair<int,int>,3> parts;
    int index=0;
    for (int x:s) if (x!=a) {
        int z=3*distance(a,x);
        parts[index++]={z%m,z/m};
    }
    std::sort(parts.begin(),parts.end());
    int code=0;
    for (auto part:parts) code=3*code+part.second;
    if (code==26) return b;  // (2,2,2)
    if (code!=16 && code!=21 && code!=22 && code!=23 && code!=25) return a;
    int start=std::find(s.begin(),s.end(),b)-s.begin();
    int best=0;
    for (int i=1;i<4;++i)
        if (5*distance(b,s[(start+i)%4])-i*m > 5*distance(b,s[(start+best)%4])-best*m) best=i;
    return best%2 ? a : b;
}

int main() {
    long long rows=0;
    for (int chamber=0;chamber<15*15*15*15;++chamber) {
        int digits=chamber;
        std::array<int,5> grid{0,0,0,0,0};
        for (int rank=1;rank<5;++rank) {
            grid[rank]=5*(digits%15)+rank;
            digits/=15;
        }
        std::sort(grid.begin(),grid.end());
        for (int bits=0;bits<16;++bits) {
            Sites s{0};
            for (int i=1;i<5;++i) {
                const int p=(bits>>(i-1))&1;
                s.push_back(2*((grid[i]*m-p*75+75)/150)+p);
            }
            if (candidates(s,four).empty()) throw std::runtime_error("empty fifth domain");
            ++rows;
        }
    }
    std::cout << "All " << rows << " decorated five-mark chambers passed their deletion equations.\n";
}
