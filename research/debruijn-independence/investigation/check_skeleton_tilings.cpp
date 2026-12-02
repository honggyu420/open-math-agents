// Check endpoint-bit conditions by ranking tilings; no physical masks or SAT literals.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>

class TilingAudit {
    int m;
    std::vector<size_t> counts;
    std::vector<unsigned char> data, bits;
    std::vector<int> g;
    size_t cursor = 0, pure = 0, lower = 0, direct_deletions = 0;
    enum class Pass { ReadPure, ReadBits, CheckPure, CheckBits };

    // The even gap contributes its initial twos. Each ordinary gap then contributes
    // one three and the remaining twos. In lexicographic order, two precedes three.
    size_t tiling(int even_gap, int first_odd, int ordinary_count) const {
        size_t rank = 0;
        int weight = m - even_gap;
        for (int j = 0; j < ordinary_count; ++j) {
            int gap = g[(first_odd+j) % g.size()];
            if (weight < gap || gap < 3 || gap % 2 == 0)
                throw std::runtime_error("invalid ordinary gap");
            rank += counts.at(weight-2);
            weight -= gap;
        }
        if (weight != 0) throw std::runtime_error("tiling sum mismatch");
        return rank;
    }

    bool first_rotation() const {
        const int k = g.size();
        for (int s = 1; s < k; ++s) {
            for (int i = 0; i < k; ++i) {
                int other = g[(s+i) % k];
                if (g[i] < other) break;
                if (g[i] > other) return false;
            }
        }
        return true;
    }

    void visit(Pass pass) {
        const int k = g.size();
        if (pass == Pass::ReadPure || pass == Pass::CheckPure) {
            if (!first_rotation()) return;
            unsigned int expected = data.at(cursor++);
            if (pass == Pass::ReadPure) { ++pure; return; }
            direct_deletions += k-1;
            if (k == 1) {
                if (expected != 0) throw std::runtime_error("singleton rank");
                return;
            }
            std::vector<int> rim(k);
            for (int j = 0; j < k; ++j) {
                int merged = g[(j+k-1)%k]+g[j];
                rim[j] = bits.at(tiling(merged, j+1, k-2));
            }
            int doubles = 0;
            for (int j = 0; j < k; ++j) {
                if (rim[j] == rim[(j+1)%k]) {
                    ++doubles;
                    if ((j+rim[j])%k != int(expected))
                        throw std::runtime_error("decoded pure rank mismatch");
                }
            }
            if (doubles != 1) throw std::runtime_error("pure rim fails alternation");
            return;
        }
        const size_t id = tiling(g[0], 1, k-1);
        if (pass == Pass::ReadBits) {
            unsigned int value = data.at(cursor++);
            if (value > 1 || bits.at(id) != 2) throw std::runtime_error("bad endpoint table");
            bits[id] = value;
            return;
        }
        ++direct_deletions;
        if (k == 2) return;
        ++lower;
        int bit = bits[id];
        size_t center = tiling(g[k-1]+g[0]+g[1], 2, k-3);
        if (bit != bits[center]) return;
        size_t neighbor = bit ? tiling(g[k-2]+g[k-1]+g[0], 1, k-3)
                              : tiling(g[0]+g[1]+g[2], 3, k-3);
        if (bits[neighbor] != bit) throw std::runtime_error("endpoint implication failed");
    }

    void distribute(Pass pass, int i, int spare) {
        if (i == int(g.size())-1) {
            g[i] += 2*spare;
            visit(pass);
            g[i] -= 2*spare;
            return;
        }
        for (int z = 0; z <= spare; ++z) {
            g[i] += 2*z;
            distribute(pass, i+1, spare-z);
            g[i] -= 2*z;
        }
    }

    void scan(Pass pass, bool odd) {
        for (int k = odd ? 1 : 2; 3*k-int(!odd) <= m; k+=2) {
            g.assign(k, 3); if (!odd) g[0] = 2;
            distribute(pass, 0, (m-3*k+int(!odd))/2);
        }
    }

public:
    TilingAudit(int circumference, std::istream &input) : m(circumference),
      counts(m+1), data(std::istreambuf_iterator<char>(input), {}) {
        counts[0] = 1;
        for (int j=2; j<=m; ++j) counts[j] = counts[j-2] + (j>=3 ? counts[j-3] : 0);
        bits.assign(counts[m-2], 2);
    }
    void run() {
        scan(Pass::ReadPure, true);
        scan(Pass::ReadBits, false);
        if (data.size() != cursor || std::find(bits.begin(),bits.end(),2) != bits.end())
            throw std::runtime_error("incomplete or oversized rank stream");
        cursor = 0;
        scan(Pass::CheckPure, true);
        scan(Pass::CheckBits, false);
        if (counts[m]-pure != direct_deletions) throw std::runtime_error("incidence count");
        std::cout << m << ": " << pure << " pure ranks, " << bits.size()
                  << " endpoint bits, " << lower << " lower implications; "
                  << direct_deletions << " deletion incidences covered\n";
    }
};

int main(int argc, char **argv) {
    try {
        if (argc != 3) throw std::runtime_error("usage: check-tilings M RAW-RANKS");
        int m = std::stoi(argv[1]);
        if (m < 5 || m > 61) throw std::runtime_error("expected prime from 5 to 61");
        for (int p=2; p*p<=m; ++p)
            if (m%p == 0) throw std::runtime_error("prime required");
        std::ifstream input(argv[2], std::ios::binary);
        if (!input) throw std::runtime_error("could not open ranks");
        TilingAudit(m,input).run();
    } catch (const std::exception &ex) {
        std::cerr << ex.what() << "\n"; return 1;
    }
}
