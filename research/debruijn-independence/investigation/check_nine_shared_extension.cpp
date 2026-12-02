// Check simultaneous single-window extensions for the pairwise-compatible table.
// Compile with assertions enabled, then feed the decompressed bit table on stdin.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <vector>
using namespace std;
using Nine=array<int,9>;
constexpr int nkeys=759375,npatterns=19683;
array<unsigned char,nkeys> lower_bit;
array<bool,npatterns> locally_valid;
array<unsigned short,npatterns> requires_zero,requires_one;
vector<unsigned char> shared_demand(170859375);  // One byte per seven-digit address.
constexpr Nine powers{1,3,9,27,81,243,729,2187,6561};

// 0 and 1 are actual bits; 2 means not reached at radius one.
int first_radius(const int* g) {
    if(3*g[1]>90) return 1;
    if(3*g[0]>90 || 3*g[2]>90) return 0;
    if(3*(g[0]+g[1]+g[2])<90) return 2;
    int x=0,minimum=0,rank=0;
    for(int j=1;j<=3;j++) {
        x+=g[j-1];int score=5*x-90*j;
        if(score<minimum) {minimum=score;rank=j;}
    }
    return rank%2?2:0;
}

void build_bits(const vector<unsigned char>& table) {
    for(int key=0;key<nkeys;key++) {
        array<int,6> points{};array<int,5> g;
        int packed=key; bool special=true,small=true;
        for(int i=5;i>=1;i--) {
            int digit=packed%15;packed/=15;
            points[i]=6*digit+i;
            special=special && digit==2*i;
            small=small && digit<5;
        }
        if(small) assert(table[key]==1);
        sort(points.begin(),points.end());
        for(int j=0;j<5;j++) g[j]=points[j+1]-points[j];
        int center=first_radius(g.data()+1);
        if(center!=2) lower_bit[key]=1-center;
        else if(first_radius(g.data())!=2 || first_radius(g.data()+2)!=2) lower_bit[key]=0;
        else lower_bit[key]=special?2:table[key];  // 2 now means either endpoint bit.
    }
}

void build_validity() {
    vector<pair<int,int>> upper;
    for(int row=0;row<512;row++) {
        int equal=0,falls=0;
        for(int j=0;j<9;j++) {
            int a=(row>>j)&1,b=(row>>((j+1)%9))&1;
            equal+=a==b;if(a&&!b) falls|=1<<j;
        }
        if(equal==1) upper.push_back({row,falls});
    }
    assert(upper.size()==18);
    for(int pattern=0;pattern<npatterns;pattern++) {
        Nine bits;int code=pattern,either=-1;
        for(int j=0;j<9;j++) {
            bits[j]=code%3;code/=3;
            if(bits[j]==2) either=j;
        }
        if(either>=0) {
            int bit=powers[either];
            locally_valid[pattern]=locally_valid[pattern-2*bit] && locally_valid[pattern-bit];
            requires_zero[pattern]=requires_zero[pattern-2*bit] | requires_zero[pattern-bit];
            requires_one[pattern]=requires_one[pattern-2*bit] | requires_one[pattern-bit];
        } else {
            int rises=0;
            for(int j=0;j<9;j++) if(!bits[j] && bits[(j+1)%9]) rises|=1<<j;
            int all_zero=511,all_one=511;
            for(auto [row,falls]:upper) if((rises&falls)==rises) {
                locally_valid[pattern]=true;
                all_zero&=~row; all_one&=row;
            }
            // Neighboring lower bits enforce the two endpoints of each rise
            // identically for every completion of a shared physical window.
            int direct=rises | ((rises<<1)&511) | (rises>>8);
            requires_zero[pattern]=all_zero&~direct;
            requires_one[pattern]=all_one&~direct;
        }
    }
}

// Build the five-digit addresses by physically subtracting the root from six
// ordered sites. Fractional ranks determine both the integer borrows and the
// order in which the five integer bins are read.
Nine addresses(const Nine& fraction,const Nine& bin,int length) {
    Nine answer{};
    for(int i=0;i<9;i++) {
        array<pair<int,int>,7> digits;
        for(int h=1;h<=length;h++) {
            int j=(i+h)%9;
            int rank=(fraction[j]-fraction[i]+9)%9;
            int coarse=bin[j]-bin[i]+15*(j<i)-(fraction[j]<fraction[i]);
            digits[h-1]={rank,coarse};
        }
        sort(digits.begin(),digits.begin()+length);
        for(int h=0;h<length;h++) answer[i]=15*answer[i]+digits[h].second;
    }
    return answer;
}

struct Sweep {
    Nine current,upper_address;
    array<Nine,9> increments,upper_steps;
    uint64_t seen=0;

    void shift(int i,int repetitions) {
        for(int j=0;j<9;j++) {
            current[j]+=repetitions*increments[i][j];
            upper_address[j]+=repetitions*upper_steps[i][j];
        }
    }
    void choose_bin(int i,int available) {
        for(int extra=0;;extra++) {
            if(i==8) {
                int pattern=0;
                for(int j=0;j<9;j++) pattern+=powers[j]*lower_bit[current[j]];
                assert(locally_valid[pattern]);seen++;
                // Lower window j starts one gap to the right of its corresponding
                // seven-gap upper window, because both have the same center.
                auto collect=[&](int mask,int demand) {
                    while(mask) {
                        int j=__builtin_ctz(static_cast<unsigned>(mask));mask&=mask-1;
                        auto& seen_demand=shared_demand[upper_address[(j+8)%9]];
                        seen_demand|=demand;assert(seen_demand!=3);
                    }
                };
                collect(requires_zero[pattern],1);collect(requires_one[pattern],2);
            } else choose_bin(i+1,available-extra);
            if(extra==available) break;
            shift(i,1);
        }
        shift(i,-available);
    }
    explicit Sweep(const Nine& frac) {
        Nine bin{};
        for(int i=1;i<9;i++) bin[i]=bin[i-1]+(frac[i]<frac[i-1]);
        current=addresses(frac,bin,5);upper_address=addresses(frac,bin,7);
        for(int i=1;i<9;i++) {
            Nine shifted=bin;
            for(int j=i;j<9;j++) shifted[j]++;
            Nine next=addresses(frac,shifted,5),next_upper=addresses(frac,shifted,7);
            for(int j=0;j<9;j++) {
                increments[i][j]=next[j]-current[j];
                upper_steps[i][j]=next_upper[j]-upper_address[j];
            }
        }
        choose_bin(1,14-bin[8]);
    }
};

int main() {
    vector<unsigned char> table{istreambuf_iterator<char>(cin),istreambuf_iterator<char>()};
    assert(table.size()==nkeys && *max_element(table.begin(),table.end())==1);
    build_bits(table);build_validity(); Nine f{0,1,2,3,4,5,6,7,8};
    uint64_t all=0;int orbits=0;
    do {
        bool canonical=true;int multiplicity=9;
        for(int start=1;start<9;start++) {
            Nine rebased;
            for(int j=0;j<9;j++) rebased[j]=(f[(j+start)%9]-f[start]+9)%9;
            if(rebased<f) {canonical=false;break;}
            if(rebased==f) {multiplicity=start;break;}
        }
        if(canonical) {Sweep sweep(f);all+=multiplicity*sweep.seen;orbits++;}
    } while(next_permutation(f.begin()+1,f.end()));
    assert(orbits==4492 && all==2562890625ULL);
    uint64_t zero=count(shared_demand.begin(),shared_demand.end(),1);
    uint64_t one=count(shared_demand.begin(),shared_demand.end(),2);
    cout<<all<<" rooted nine-point chambers. Additional shared demands: "
        <<zero<<" zero, "<<one<<" one, no contradictory address.\n";
}
