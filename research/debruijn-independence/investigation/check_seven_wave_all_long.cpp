// Exhaust all possible opposite-phase interfering births outside one long gap.
// Read the decompressed seven-wave table on standard input, with assertions on.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <vector>
using namespace std;

bool triple_birth(const int* gap,int m) {
    int total=gap[0]+gap[1]+gap[2];
    if(3*total<m) return false;
    int prefix=0,low=0,rank=0;
    for(int i=1;i<=3;i++) {
        prefix+=gap[i-1];
        int score=5*prefix-i*m;
        if(score<low) { low=score;rank=i; }
    }
    return rank%2==0;
}

bool birth(const int* gap,int radius,int m,const vector<unsigned char>& table) {
    if(radius==1) return triple_birth(gap,m);
    for(int j=0;j<3;j++) if(triple_birth(gap+j,m)) return false;
    array<pair<int,int>,5> parts;
    int total=0;
    for(int j=0;j<5;j++) {
        total+=gap[j];
        parts[j]={(15*total)%m,(15*total)/m};
    }
    sort(parts.begin(),parts.end());
    int index=0;
    for(auto p:parts) {
        assert(p.second<10);  // The exceptional affine address includes digit 10.
        index=15*index+p.second;
    }
    return table[index]==0;
}

int main() {
    vector<unsigned char> table{istreambuf_iterator<char>(cin),istreambuf_iterator<char>()};
    assert(table.size()==759375 && *max_element(table.begin(),table.end())==1);
    for(int a=1;a<=2;a++) for(int b=1;b<=2;b++) for(int d=1;d<=a+b;d++) {
        if(d<=abs(a-b) || (d+a+b)%2==0) continue;
        const int width=a+d+b+1,denom=width+1,m=15*denom;
        uint64_t chambers=1,admissible=0;
        for(int j=0;j<width;j++) chambers*=10;
        for(uint64_t record=0;record<chambers;record++) {
            uint64_t digits=record;
            array<int,9> points{},gaps{};
            for(int j=1;j<=width;j++) {
                points[j]=denom*(digits%10)+j;
                digits/=10;
            }
            sort(points.begin()+1,points.begin()+width+1);
            for(int j=0;j<width;j++) gaps[j]=points[j+1]-points[j];
            if(3*(*max_element(gaps.begin(),gaps.begin()+width))>=m) continue;
            admissible++;
            assert(!birth(gaps.data(),a,m,table) || !birth(gaps.data()+a+d-b,b,m,table));
        }
        cout<<a<<' '<<b<<' '<<d<<": "<<admissible<<" admissible out of "<<chambers<<'\n';
    }
}
