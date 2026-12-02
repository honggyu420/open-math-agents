// Verify the endpoint bits on every rooted 15-grid chamber of seven gaps.
// Compile with c++ -O3 -std=c++17; feed the decompressed byte table on stdin.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <vector>
using namespace std;
using Gaps=array<int,7>;
constexpr int m=105;
struct State { bool active; int bit; };
struct Result { int bit; bool star; };

State triple(int x,int y,int z) {
    if (3*y>m) return {true,1};
    if (3*x>m || 3*z>m) return {true,0};
    if (3*(x+y+z)<m) return {false,1};
    array<int,4> values{0,5*x-m,5*(x+y)-2*m,5*(x+y+z)-3*m};
    int rank=min_element(values.begin(),values.end())-values.begin();
    return {rank%2==0,rank%2};
}

Result bit(const Gaps& g,int deleted,const vector<unsigned char>& table) {
    array<int,5> w;
    for(int i=0;i<5;i++) w[i]=g[(deleted+i+1)%7];
    const auto mid=triple(w[1],w[2],w[3]);
    if(mid.active) return {1-mid.bit,false};
    if(triple(w[0],w[1],w[2]).active || triple(w[2],w[3],w[4]).active)
        return {0,false};
    // Subtract the root from all six points, then rank their nonzero fractions.
    array<pair<int,int>,5> parts;
    int p=0;
    for(int j=0;j<5;j++) {
        p+=w[j];
        parts[j]={(15*p)%m,(15*p)/m};
    }
    sort(parts.begin(),parts.end());
    int index=0;
    bool central=true;
    for(int j=0;j<5;j++) {
        assert(parts[j].first!=0 && (j==0 || parts[j-1].first<parts[j].first));
        index=15*index+parts[j].second;
        central=central && parts[j].second==2*(j+1);
    }
    return {table[index],central};
}

int main() {
    vector<unsigned char> table{istreambuf_iterator<char>(cin),istreambuf_iterator<char>()};
    assert(table.size()==759375 && *max_element(table.begin(),table.end())==1);
    array<uint64_t,8> histogram{};
    // Each of the six nonzero fraction ranks independently chooses one integer bin.
    for(int code=0;code<11390625;code++) {
        int z=code;
        array<int,7> sites{};
        for(int i=1;i<7;i++){sites[i]=7*(z%15)+i;z/=15;}
        sort(sites.begin(),sites.end());
        Gaps g;
        for(int i=0;i<7;i++) g[i]=(sites[(i+1)%7]+m-sites[i])%m;
        array<int,7> b;
        array<int,7> stars{};int number=0;
        for(int j=0;j<7;j++) {
            auto result=bit(g,j,table);b[j]=result.bit;
            if(result.star) stars[number++]=j;
        }
        histogram[number]++;
        if(number==7) { for(int d:g)assert(d==15); continue; }
        assert(number<=2);
        if(number==2) {
            int j=stars[0];if(stars[1]!=(j+1)%7) j=stars[1];
            assert(stars[0]==(j+1)%7 || stars[1]==(j+1)%7);
            // A whole chamber strictly below 2m/15 is strictly below m/7.
            assert((15*g[j])/m<=1);
        }
        for(int fill=0;fill<(1<<number);fill++) {
            if(number==2 && fill==3) continue;
            for(int i=0;i<number;i++) b[stars[i]]=(fill>>i)&1;
            int equals=0;
            for(int j=0;j<7;j++) equals+=b[j]==b[(j+1)%7];
            assert(equals==1);
        }
    }
    assert(histogram[0]==11390463 && histogram[1]==154 && histogram[2]==7 && histogram[7]==1);
    cout << "Rooted seven chambers checked: 11,390,625; central multiplicities 0,1,2,7: "
         << histogram[0] << ", " << histogram[1] << ", " << histogram[2] << ", " << histogram[7] << '\n';
}
