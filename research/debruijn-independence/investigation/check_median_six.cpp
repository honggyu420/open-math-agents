/* Replay all five subshape decisions against every six-mark 15-grid chamber. */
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
    std::array<std::pair<int,int>,3> parts;
    int index=0;
    for (int x:s) if (x!=a) {
        int z=3*distance(a,x);
        parts[index++]={z%m,z/m};
    }
    std::sort(parts.begin(),parts.end());
    int code=0;
    for (auto part:parts) code=3*code+part.second;
    if (odd==1) return code==13 || code==22 || code==25 || code==26 ? a : b;
    if (code==26) return b;  // (2,2,2)
    if (code!=16 && code!=21 && code!=22 && code!=23 && code!=25) return a;
    int start=std::find(s.begin(),s.end(),b)-s.begin();
    int best=0;
    for (int i=1;i<4;++i)
        if (5*distance(b,s[(start+i)%4])-i*m > 5*distance(b,s[(start+best)%4])-best*m) best=i;
    return best%2 ? a : b;
}


int five(const Sites& s) {
    const Sites options=candidates(s,four);
    if (options.size()==1) return options[0];
    if (options.size()!=2) throw std::runtime_error("invalid fifth domain");
    int a=options[0], b=options[1];
    if (parity(a,b)) std::swap(a,b);
    int start=std::find(s.begin(),s.end(),a)-s.begin(), bits=0;
    for (int i=0;i<5;++i)
        bits=2*bits+parity(s[(start+i)%5],s[(start+i+1)%5]);
    return bits==7 ? b : a;
}

template<size_t N>
std::array<int,N> grid(int id) {
    std::array<int,N> s{};
    for (int rank=1;rank<(int)N;++rank) {
        s[rank]=N*(id%15)+rank;
        id/=15;
    }
    std::sort(s.begin(),s.end());
    return s;
}

int main() {
    // Each row stores the selected fifth leader's index in increasing order.
    std::vector<unsigned char> winner(50625*16);
    for (int code=0;code<50625;++code) {
        auto shape=grid<5>(code);
        for (int bits=0;bits<16;++bits) {
            Sites positions{0};
            for (int i=1;i<5;++i) {
                int bit=(bits>>(i-1))&1;
                positions.push_back(2*((shape[i]*m-bit*75+75)/150)+bit);
            }
            int selected=five(positions);
            winner[16*code+bits]=std::find(positions.begin(),positions.end(),selected)-positions.begin();
        }
    }
    long long count=0;
    for (int code=0;code<759375;++code) {
        const auto s=grid<6>(code);
        std::array<int,6> child{};
        for (int j=0;j<6;++j) {
            int root=j==0 ? 1 : 0, k=0;
            std::array<std::pair<int,int>,4> parts;
            for (int i=0;i<6;++i) if (i!=root && i!=j) {
                int x=s[i]-s[root];
                parts[k++]={x%6,x/6};
            }
            std::sort(parts.begin(),parts.end());
            for (auto it=parts.rbegin();it!=parts.rend();++it)
                child[j]=15*child[j]+it->second;
        }
        for (int bits=0;bits<32;++bits) {
            int upper=63;
            const int physical=2*bits;
            auto forecast=[&](int j,int a) {
                return ((physical>>a)^(physical>>j)^(a<j))&1;
            };
            for (int j=0;j<6;++j) {
                int root=j==0 ? 1 : 0, k=0, sub=0;
                for (int i=0;i<6;++i) if (i!=root && i!=j)
                    sub|=(((physical>>i)^(physical>>root))&1)<<k++;
                int rank=winner[16*child[j]+sub];
                int f=forecast(j,rank+(rank>=j));
                for (int a=0;a<6;++a)
                    if (a!=j && forecast(j,a)!=f) upper &= ~(1<<a);
            }
            if (!upper) throw std::runtime_error("empty sixth domain");
            ++count;
        }
    }
    std::cout << "All " << count << " decorated six-mark chambers passed their deletion equations." << std::endl;
}
