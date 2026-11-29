#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
constexpr int seven_count=11390625,six_count=759375;
array<uint8_t,50625> five_tab;
int six_id(const int*x) {
    int bins[7]={};
    for(int k=2;k<=6;++k){int d=x[k]-x[0];bins[d%7]=1+d/7;}
    int id=0;for(int k=1;k<7;++k)if(bins[k])id=15*id+bins[k]-1;
    return id;
}
int five(const int*x) {
    int bins[7]={};
    for(int k=1;k<=4;++k){int d=x[k]-x[0];bins[d%7]=1+d/7;}
    int id=0;for(int k=1;k<7;++k)if(bins[k])id=15*id+bins[k]-1;
    return five_tab[id];
}
using Vars=array<int,7>;
int main(int argc,char** argv){
    if(argc!=3){ std::cerr<<"usage: propagate five-table output-switch-domains\\n"; return 1; }
    ifstream f(argv[1],ios::binary);f.read((char*)five_tab.data(),five_tab.size());
    vector<Vars> vars(seven_count);vector<uint8_t> base(seven_count);
    vector<int> allowed(six_count,3),temp;
    int pattern[7]={};
    for(int a=0;a<7;++a)for(int j=0;j<7;++j)pattern[a] |= (((7+a-j)%7)%2)<<j;
    for(int id=0;id<seven_count;++id) {
        int x[14]{};int k=id;
        for(int r=6;r>=1;--r){x[r]=(k%15)*7+r;k/=15;}
        sort(x+1,x+7);
        for(int j=0;j<7;++j)x[j+7]=x[j]+105;
        int u[7];
        for(int j=0;j<7;++j)u[j]=five(x+j+1);
        for(int j=0;j<7;++j) {
            int v=six_id(x+(j+6)%7);
            vars[id][j]=v;base[id]|=((1+u[j])%2)<<j;
            if(u[j]!=0 ||u[(j+1)%7]%2)allowed[v]=1;
        }
    }
    // Domain bit zero means keep the original forecast, bit one means toggle.
    // Proposals are tested independently on each of their seven deletions.
    for(int layer=1;;++layer) {
        temp=allowed;
        long long failed=0,bad=0;
        int example=-1;
        for(int id=0;id<seven_count;++id) {
            const Vars& vv=vars[id];
            int forbid_one=0,forbid_zero=0;
            for(int j=0;j<7;++j) {
                int v=allowed[vv[j]];
                forbid_one |= ((v&2)==0)<<j;
                forbid_zero |= ((v&1)==0)<<j;
            }
            int can1=0,can0=0;
            for(int a=0;a<7;++a) {
                int need=base[id]^pattern[a];
                int conflict=(need & forbid_one)|(~need & forbid_zero);
                if(conflict&~(1<<a))continue;
                can1|=need|(1<<a);can0|=~need|(1<<a);
            }
            if(!can0&&!can1) {++failed; if(example<0)example=id; continue;}
            for(int j=0;j<7;++j)
                temp[vv[j]] &= ((can0>>j)&1) | (2*((can1>>j)&1));
        }
        int diff=0,free=0;
        for(int j=0;j<six_count;++j){bad+=!temp[j];diff+=temp[j]!=allowed[j];free+=temp[j]==3;}
        cout<<"round "<<layer<<" changes "<<diff<<" remaining free "<<free<<" empty var "<<bad<<" empty shapes "<<failed<<" example "<<example<<endl;
        if(failed||bad) return 2;
        if(!diff) {
            ofstream o(argv[2],ios::binary);
            for(auto v:temp)o.put((char)v);
            if(!o) return 3;
            break;
        }
        allowed.swap(temp);
    }
}
