// Apply the ordered first-ring assignment to the order-32 descent seed and
// identify every deficient necklace of the resulting independent set.
#include "frontier_seed.hpp"
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using U = std::uint32_t;
using W = std::uint64_t;
constexpr W mask = (W(1) << 33) - 1;
static W rotate(W w, int k=1) { return ((w << k) & mask) | (w >> (33-k)); }
static W canonical(W w) {
    W best = w;
    for(int i=1;i<33;++i) { w=rotate(w); best=std::min(best,w); }
    return best;
}
static int period(W w) {
    for (int p : {1,3,11}) if (rotate(w,p)==w) return p;
    return 33;
}
static bool periodic_mask(W w) {
    W d=w&~rotate(w);
    return d && (rotate(d,11)==d || rotate(d,3)==d);
}
static bool within_two(W w) {
    if(periodic_mask(w)) return true;
    for(int x=0;x<33;++x) {
        W u=w^(W(1)<<x);
        if(periodic_mask(u))return true;
        for(int y=0;y<x;++y)if(periodic_mask(u^(W(1)<<y)))return true;
    }
    return false;
}
static std::array<U,4> neighbors(U w) {
    return {w<<1,(w<<1)|1U,w>>1,(w>>1)|(1U<<31)};
}
static void unique(std::vector<U>& xs) {
    std::sort(xs.begin(),xs.end());xs.erase(std::unique(xs.begin(),xs.end()),xs.end());
}
int main(int argc,char** argv) {
    if(argc!=3){std::cerr<<"expected seed bitmap and verified ordered first-ring words\n";return 2;}
    FrontierSeed seed(argv[1]);
    std::ifstream pins(argv[2],std::ios::binary);
    std::vector<U> added,removed;
    U last=0,count=0;
    unsigned char b[4];
    while(pins.read(reinterpret_cast<char*>(b),4)) {
        U w=U(b[0])|(U(b[1])<<8)|(U(b[2])<<16)|(U(b[3])<<24);
        if(count++ && w<=last)throw std::runtime_error("unordered pins");
        last=w;
        if(!seed.has(w))added.push_back(w);
    }
    if(pins.gcount()!=0 || count!=3439891)throw std::runtime_error("invalid first-ring list");
    W mandatory=0;
    auto check_ordered=[&](auto&& self,U w,int k)->void {
        if(k==16) {
            if((w&(w+1U))==0 && std::popcount(w)%2)return;
            if(!seed.has(w))throw std::runtime_error("ordered word absent from seed");
            ++mandatory;return;
        }
        for(U pair:{0U,1U,3U})self(self,(w<<2)|pair,k+1);
    };
    check_ordered(check_ordered,0,0);
    for(U w:added)for(U v:neighbors(w))if(v!=w){
        if(std::binary_search(added.begin(),added.end(),v))throw std::runtime_error("adjacent additions");
        if(seed.has(v))removed.push_back(v);
    }
    unique(removed);
    for(U w:removed)if((((w>>1)&~w&0x55555555U)==0) &&
                        !((w&(w+1U))==0 && std::popcount(w)%2))
                            throw std::runtime_error("compulsory word removed");
    std::vector<W> events;
    events.reserve(2*(added.size()+removed.size()));
    for(auto row : {std::pair{&removed,0U},std::pair{&added,1U}})
        for(U w:*row.first)for(U v:{0U,1U})events.push_back(2*canonical(2*W(w)+v)+row.second);
    std::sort(events.begin(),events.end());
    std::array<W,17> histogram{};
    W repeat_fixed=0,total_deficit=0;
    W second=0,third=0;
    for(size_t i=0;i<events.size();) {
        W circle=events[i]>>1;
        int change=0;
        while(i<events.size() && (events[i]>>1)==circle)change+=(events[i++]&1)?1:-1;
        W desc=circle&~rotate(circle);
        if(!desc)throw std::runtime_error("altered constant");
        int p=period(desc),d=period(circle);
        int old_deficit=(d/p-1)/2;
        int deficit=old_deficit-change;
        if(deficit<0 || deficit>16)throw std::runtime_error("invalid cycle count");
        if(old_deficit) { if(deficit)throw std::runtime_error("unrepaired center"); repeat_fixed+=old_deficit; }
        if(deficit) {
            ++histogram[deficit];total_deficit+=deficit;
            if(within_two(circle))++second;else ++third;
        }
    }
    W size=2082402101ULL+added.size()-removed.size(),upper=2082408355ULL;
    if(repeat_fixed!=12508 || total_deficit!=2*(upper-size))throw std::runtime_error("incidence check failed");
    W damaged=std::accumulate(histogram.begin(),histogram.end(),W(0));
    std::cout<<"compulsory "<<mandatory<<", additions "<<added.size()<<", removals "<<removed.size()
             <<", selected "<<size<<", shortfall "<<upper-size<<"\n";
    std::cout<<"sharp necklaces "<<260301176-damaged<<", deficient "<<damaged<<", distance two "<<second
             <<", distance three "<<third<<", incidences short "<<total_deficit<<"\n";
    std::cout<<"nonzero deficit histogram";
    for(U i=1;i<histogram.size();++i)if(histogram[i])std::cout<<" "<<i<<":"<<histogram[i];
    std::cout<<"\n";
}
