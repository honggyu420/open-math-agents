// Count pure nine-point chambers passing the seven-wave rule with no later births.
// Compile with assertions and optimization; read the decompressed H7 table on stdin.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <vector>
using namespace std;

enum State { waiting, active_zero, active_one, depends_on_seven };
using Nine=array<int,9>;
using Matrix=array<Nine,9>;
using Counts=array<uint64_t,3>;
constexpr int table_size=759375;
vector<unsigned char> bits;
array<State,table_size> five_states;
array<unsigned char,1<<18> outcome;
vector<Nine> ambiguous_shapes;

State triple(const int* g,int m) {
    if(3*g[1]>m) return active_one;
    if(3*max(g[0],g[2])>m) return active_zero;
    if(3*(g[0]+g[1]+g[2])<m) return waiting;
    int x=0,minimum=0,rank=0;
    for(int j=1;j<=3;j++) {
        x+=g[j-1];int score=5*x-j*m;
        if(score<minimum) {minimum=score;rank=j;}
    }
    return rank%2?waiting:active_zero;
}

State five(const int* g,int m,bool refine) {
    State middle=triple(g+1,m);
    if(middle!=waiting) return middle==active_zero?active_one:active_zero;
    if(triple(g,m)!=waiting || triple(g+2,m)!=waiting) return active_zero;
    array<pair<int,int>,5> digits;
    int x=0,minimum=0,rank=0;
    for(int j=1;j<=5;j++) {
        x+=g[j-1]; digits[j-1]={(15*x)%m,(15*x)/m};
        int score=7*x-j*m;
        if(score<minimum) {minimum=score;rank=j;}
    }
    sort(digits.begin(),digits.end());
    int code=0;bool special=true;
    for(int j=0;j<5;j++) {
        code=15*code+digits[j].second;
        special=special && digits[j].second==2*(j+1);
    }
    if(special && !refine) return depends_on_seven;
    return (special?rank%2:bits[code])?waiting:active_zero;
}

void build_lookup() {
    for(int code=0;code<table_size;code++) {
        array<int,6> x{};int digits=code;
        for(int r=5;r>=1;r--) {x[r]=6*(digits%15)+r;digits/=15;}
        sort(x.begin(),x.end());
        array<int,5> g;
        for(int j=0;j<5;j++) g[j]=x[j+1]-x[j];
        five_states[code]=five(g.data(),90,false);
    }
    // Two bits encode each of nine lower states; a special entry can take either
    // waiting or active-zero, depending on its finer affine comparison.
    for(int code=0;code<(1<<18);code++) {
        Nine state{},row{};int special=-1;
        for(int i=0;i<9;i++) {
            state[i]=(code>>(2*i))&3;
            if(state[i]==depends_on_seven) special=i;
        }
        if(special>=0) {
            int base=code&~(3<<(2*special));
            int left=outcome[base],right=outcome[base|(1<<(2*special))];
            outcome[code]=left==right?left:1;
            continue;
        }
        for(int i=0;i<9;i++) {
            int l=state[i],c=state[(i+1)%9],r=state[(i+2)%9];
            row[i]=c==active_zero || (l==waiting && c==waiting && r==waiting);
        }
        int equal=0;
        for(int i=0;i<9;i++) equal+=row[i]==row[(i+1)%9];
        outcome[code]=equal==1?2:0;
    }
}

// For a fixed circular order of fraction ranks, the nine sample gaps are
// 9*x[i]+r[i], where the nonnegative quotients form one weak composition.
// Each six-point address is linear in the quotients. Moving one unit from the
// last quotient to another updates all nine addresses by a precomputed column.
struct CompositionCount {
    Nine residues,quotient{},address{};
    Matrix increment{};
    Counts counts{};

    void move(int slot,int count) {
        for(int i=0;i<9;i++) address[i]+=count*increment[slot][i];
    }

    void visit(int slot,int remaining) {
        for(int x=0;;x++) {
            quotient[slot]=x;
            if(slot==7) {
                quotient[8]=remaining-x;
                int code=0;
                for(int i=0;i<9;i++) code|=five_states[address[i]]<<(2*i);
                counts[outcome[code]]++;
                if(outcome[code]==1) {
                    Nine g;
                    for(int j=0;j<9;j++) g[j]=9*quotient[j]+residues[j];
                    ambiguous_shapes.push_back(g);
                }
            } else visit(slot+1,remaining-x);
            if(x==remaining) break;
            move(slot,1);
        }
        move(slot,-remaining);
    }

    explicit CompositionCount(Nine r):residues(r) {
        int total=0;for(int x:r) total+=x;
        int spare=15-total/9;
        Matrix coefficient{};
        for(int i=0;i<9;i++) {
            array<pair<int,int>,5> order;
            int prefix=0;
            for(int h=1;h<=5;h++) {
                prefix+=r[(i+h-1)%9];order[h-1]={prefix%9,h};
            }
            sort(order.begin(),order.end());
            for(auto [fraction,h]:order) {
                for(int& x:coefficient[i]) x*=15;
                int offset=0;
                for(int j=0;j<h;j++) {coefficient[i][(i+j)%9]++;offset+=r[(i+j)%9];}
                address[i]=15*address[i]+offset/9;
            }
            address[i]+=spare*coefficient[i][8];
            for(int h=0;h<9;h++) increment[h][i]=coefficient[i][h]-coefficient[i][8];
        }
        visit(0,spare);
    }
};

uint64_t refine(const Nine& g) {
    Nine pos{};for(int i=1;i<9;i++) pos[i]=pos[i-1]+g[i-1];
    uint64_t valid=0;
    for(int code=0;code<5764801;code++) {  // 7^8
        Nine fine{};int bins=code;
        for(int j=1;j<=8;j++) {fine[j]=9*(bins%7)+j;bins/=7;}
        sort(fine.begin(),fine.end());
        array<int,10> x{};array<int,18> gap{};
        for(int j=0;j<9;j++) x[j]=63*(pos[j]/9)+fine[pos[j]%9];
        x[9]=945;
        for(int j=0;j<9;j++) gap[j]=gap[j+9]=x[j+1]-x[j];
        int states=0;
        for(int j=0;j<9;j++) states|=five(gap.data()+j,945,true)<<(2*j);
        assert(outcome[states]!=1);
        valid+=outcome[states]==2;
    }
    return valid;
}

int main() {
    bits.assign(istreambuf_iterator<char>(cin),istreambuf_iterator<char>());
    assert(bits.size()==table_size && *max_element(bits.begin(),bits.end())==1);
    build_lookup();
    Nine order{0,1,2,3,4,5,6,7,8};Counts totals{};int classes=0;
    do {
        Nine r;
        for(int i=0;i<9;i++) r[i]=(order[(i+1)%9]+9-order[i])%9;
        bool first=true;int period=9;
        for(int j=1;j<9;j++) {
            Nine turn=r;rotate(turn.begin(),turn.begin()+j,turn.end());
            if(turn==r) {period=j;break;}
            if(turn<r) {first=false;break;}
        }
        if(!first) continue;
        classes++;
        auto earlier=ambiguous_shapes.size();
        CompositionCount run(r);
        if(ambiguous_shapes.size()!=earlier) assert(period==9);
        for(int j=0;j<3;j++) totals[j]+=period*run.counts[j];
    } while(next_permutation(order.begin()+1,order.end()));
    assert(classes==4492 && totals==Counts({243012132,18,2319878475ULL}));
    assert(ambiguous_shapes.size()==2);
    uint64_t fine_valid=totals[2]*5764801ULL;
    for(auto g:ambiguous_shapes) {
        auto good=refine(g);assert(good==1873478);fine_valid+=9*good;
    }
    assert(fine_valid==13373637786281079ULL);
    cout<<"Passing rooted fine chambers: "<<fine_valid<<" / 14774554437890625\n";
}
