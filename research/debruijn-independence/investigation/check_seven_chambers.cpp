/* Enumerate seven-point fractional chambers for the fair and affine switch rules.
   The 15^4 one-byte five-point table is written by check_seven_switches.py.
   The inner 7^6 cells are counted simultaneously as intersection bitsets. */
#include <algorithm>
#include <array>
#include <cstdint>
#include <vector>
#include <fstream>
#include <tuple>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>

using Shape = std::array<int, 7>;
std::array<unsigned char, 50625> five_table;

int five(const std::array<int,14>& points, int start, int circumference) {
    std::array<std::pair<int,int>,4> cuts;
    for (int i = 0; i < 4; ++i) {
        int coordinate = 15 * (points[start+1+i] - points[start]);
        cuts[i] = {coordinate % circumference, coordinate / circumference};
    }
    std::sort(cuts.begin(), cuts.end());
    int key = 0;
    for (auto [fraction, bin] : cuts) key = 15*key + bin;
    return five_table[key];
}

constexpr int micro_count = 117649;
constexpr int words_count = (micro_count+63)/64;
constexpr int comparison_count = 7*7*13;
std::array<std::vector<uint64_t>,comparison_count> planes;
std::map<std::vector<int>,int> intersection_cache;

// A microcell determines the truth of d+7*(f_a-f_b)>0 on the whole cell.
// Index zero is the rooted position and always has fractional part zero.

int comparison_id(int a, int b, int d) { return (7*a+b)*13+d+6; }

void prepare_planes() {
    for (auto& plane:planes) plane.assign(words_count,0);
    for (int cell=0;cell<micro_count;++cell) {
        Shape x{};
        int z=cell;
        for (int i=1;i<=6;++i) { x[i]=7*(z%7)+i; z/=7; }
        std::sort(x.begin()+1,x.end());
        int word=cell>>6;
        uint64_t bit=uint64_t(1)<<(cell&63);
        for (int a=0;a<7;++a) for(int b=0;b<7;++b) if(a!=b)
            for (int d=-6;d<=6;++d)
                if (7*d+x[a]-x[b]>0) planes[comparison_id(a,b,d)][word] |= bit;
    }
}

int intersection_mass(std::vector<int>& ids) {
    if (ids.empty()) return micro_count;
    std::sort(ids.begin(),ids.end());
    auto entry=intersection_cache.try_emplace(ids,-1).first;
    if(entry->second>=0) return entry->second;
    int total=0;
    for (int w=0;w<words_count;++w) {
        uint64_t mask=planes[ids[0]][w];
        for(size_t j=1;j<ids.size();++j) mask&=planes[ids[j]][w];
        total+=__builtin_popcountll(mask);
    }
    return entry->second=total;
}

// For an ordered top and runner-up, the winner among the survivors of each
// deletion is determined. Require only comparisons with uncertain outcomes.
int exact_mass(const std::array<int,14>& pts, const Shape& lower, const Shape& movable) {
    Shape better{}, score{}, rank{};
    for (int i=0;i<7;++i) {score[i]=7*(pts[i]/7)-15*i; rank[i]=pts[i]%7;}
    for (int i=0;i<7;++i) for (int k=0;k<7;++k) if(i!=k) {
        int smallest=score[k]-score[i] - (rank[k]<rank[i]?7:0);
        if (smallest>=0) better[i] |= 1<<k;
    }
    std::array<std::pair<int,int>,42> accepted{};
    int count=0, rejected=0;
    for (int top=0;top<7;++top) if(!better[top])
        for(int next=0;next<7;++next) if(next!=top && !(better[next]&~(1<<top))) {
            bool found=false;
            for(int a=0;a<7 && !found;++a) {
                bool valid=true;
                for(int j=0;j<7 && valid;++j) if(a!=j) {
                    int target = top==j ? next : top;
                    int forecast = movable[j] ? ((((7+target-j)%7)%2) ^ (movable[j]==2)) : (1+lower[j])%2;
                    valid = (7+a-j)%7%2==forecast;
                }
                found=valid;
            }
            if(found) accepted[count++]={top,next}; else ++rejected;
        }
    if(!rejected) return micro_count;
    if(!count) return 0;
    int total=0;
    for(int h=0;h<count;++h) {
        auto [top,next]=accepted[h];
        std::vector<int> ids;
        auto require=[&](int a,int b) {
            if(!(better[b]&(1<<a)))
                ids.push_back(comparison_id(rank[a],rank[b],score[a]-score[b]));
        };
        require(top,next);
        for(int j=0;j<7;++j) if(j!=top && j!=next) require(next,j);
        total+=intersection_mass(ids);
    }
    if(total>micro_count) throw std::logic_error("overlapping affine regions");
    return total;
}

// Direct comparison of all scores on each cell, as a cross-check on the
// bitset intersections for a sample of chambers with mixed outcomes.
int direct_mass(const std::array<int,14>& points, const Shape& lower, const Shape& movable) {
    int count = 0;
    for (int cell=0;cell<micro_count;++cell) {
        Shape fractions{},score{};
        int code=cell;
        for (int i=1;i<7;++i) { fractions[i]=7*(code%7)+i; code/=7; }
        std::sort(fractions.begin()+1,fractions.end());
        for (int i=0;i<7;++i) {
            int position=49*(points[i]/7)+fractions[points[i]%7];
            score[i]=7*position-735*i;
        }
        Shape forecast{};
        for (int j=0;j<7;++j) {
            int best=(j+1)%7;
            for (int i=0;i<7;++i) if(i!=j && score[i]>score[best]) best=i;
            forecast[j]=movable[j] ? ((((7+best-j)%7)%2) ^ (movable[j]==2)) : (1+lower[j])%2;
        }
        for(int a=0;a<7;++a) {
            bool valid=true;
            for(int j=0;j<7;++j) if(j!=a && ((7+a-j)%7)%2 != forecast[j]) valid=false;
            count+=valid;
        }
    }
    return count;
}

int six_id(const int*x) {
    int bins[7]={};
    for(int k=2;k<=6;++k){int d=x[k]-x[0];bins[d%7]=1+d/7;}
    int id=0;for(int k=1;k<7;++k)if(bins[k])id=15*id+bins[k]-1;
    return id;
}

int main(int argc, char** argv) {
    if (argc < 2 || argc > 4) throw std::runtime_error("supply a five-table binary filename");
    std::ifstream input(argv[1], std::ios::binary);
    input.read(reinterpret_cast<char*>(five_table.data()), five_table.size());
    if (!input || *std::max_element(five_table.begin(), five_table.end()) > 4)
        throw std::runtime_error("invalid five-point lookup table");
    std::map<std::tuple<int,int,int>,int> counts;
    std::vector<uint8_t> lookup;
    if (argc==4) {
        lookup.resize((759375+3)/4);
        std::ifstream switches(argv[3],std::ios::binary);
        switches.read(reinterpret_cast<char*>(lookup.data()),lookup.size());
        if (!switches || lookup.back()>>6) throw std::runtime_error("invalid repair table");
    }
    std::vector<uint8_t> allowed;
    if (argc==3) {
        allowed.resize(759375);
        std::ifstream perm(argv[2],std::ios::binary);
        perm.read(reinterpret_cast<char*>(allowed.data()), allowed.size());
        if (!perm || *std::min_element(allowed.begin(),allowed.end())<1 ||
            *std::max_element(allowed.begin(),allowed.end())>3)
            throw std::runtime_error("invalid switch domains");
    }
    long long mass=0;
    prepare_planes();
    int checked_mixed = 0;
    for (int chamber = 0; chamber < 11390625; ++chamber) {
        std::array<int,14> points{};
        int code = chamber;
        for (int i = 1; i < 7; ++i) {
            points[i] = 7*(code % 15) + i;
            code /= 15;
        }
        std::sort(points.begin()+1, points.begin()+7);
        for (int i = 0; i < 7; ++i) points[7+i] = points[i]+105;
        Shape lower{}, movable{};
        for (int j = 0; j < 7; ++j) lower[j] = five(points, j+1, 105);
        for (int j = 0; j < 7; ++j) movable[j] = lower[j] == 0 && lower[(j+1)%7]%2 == 0;
        if (!allowed.empty()) for(int j=0;j<7;++j) {
            int v=six_id(points.data()+(j+6)%7);
            if(allowed[v]==2) ++lower[j];
            movable[j]=allowed[v]==3;
        }
        if (!lookup.empty()) for(int j=0;j<7;++j) {
            int id=six_id(points.data()+(j+6)%7);
            int table_value=(lookup[id/4]>>(2*(id%4)))&3;
            if (!movable[j] && table_value) throw std::runtime_error("invalid six-point switch");
            movable[j] = table_value==2 ? 1 : table_value==1 ? 2 : 0;
            if (table_value==3) ++lower[j];
        }
        int affine = exact_mass(points,lower,movable);
        mass += affine;
        if (checked_mixed < 8 && ((affine && affine < micro_count) ||
                (!lookup.empty() && chamber%1373219==188))) {
            int direct = direct_mass(points,lower,movable);
            if (direct != affine) throw std::runtime_error("microchamber count mismatch");
            ++checked_mixed;
        }
        if (!lookup.empty()) {
            if (affine!=micro_count) throw std::runtime_error("uncovered universal repair chamber");
            continue;
        }
        int possible = 0, frozen = 0, successes = 0;
        int variable_count = std::accumulate(movable.begin(),movable.end(),0);
        for (int a = 0; a < 7; ++a) {
            bool admissible = true, unchanged = true;
            for (int j = 0; j < 7; ++j) {
                if (j == a || ((7+a-j)%7)%2 == (1+lower[j])%2) continue;
                unchanged = false;
                if (!movable[j]) admissible = false;
            }
            if (admissible) {
                ++possible;
                successes += 128 >> (variable_count-movable[a]);
            }
            if (unchanged) ++frozen;
        }
        if (successes <= 0 || successes > 128) throw std::runtime_error("success count out of range");
        ++counts[{frozen,possible,successes}];
    }
    std::cout << "affine accepted cells " << mass << "/" << (11390625LL*micro_count) << "\n";
    for (auto const& [group,count] : counts) {
        auto [frozen,possible,successes] = group;
        std::cout << "frozen " << frozen << " adjustable " << possible << " fair success "
                  << successes << "/128 chambers " << count << "\n";
    }
}
