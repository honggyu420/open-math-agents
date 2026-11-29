// Reproduce the order-32 compatibility count from the first-ring solution.
// Input is its little-endian uint32 list of selected binary words.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using U = std::uint32_t;
using W = std::uint64_t;
constexpr W mask = (W(1) << 33) - 1;
constexpr U block_mask = 2047;

static W rotate(W w, int i) { return ((w << i) & mask) | (w >> (33 - i)); }
static bool repeated(W w) {
    W d = w & ~rotate(w, 1);
    return d != 0 && (rotate(d, 11) == d || rotate(d, 3) == d);
}
static bool in_first_ring(W w) {
    if (repeated(w)) return true;
    for (int i = 0; i < 33; ++i) if (repeated(w ^ (W(1) << i))) return true;
    return false;
}
static bool first_site_is_cut(U full) {
    // Position zero of a block is just after the distinguished descent.
    U z = full, best = full;
    int shift = 0;
    for (int i = 1; i < 11; ++i) {
        z = ((z << 1) & block_mask) | (z >> 10);
        if (z < best) { best = z; shift = i; }
    }
    std::string bits;
    for (int j = 10; j >= 0; --j) bits += (best >> j) & 1 ? '1' : '0';
    const std::array<std::string, 5> moved{
        "00000010001", "00000100101", "00001001001", "00010010101", "00010100101"};
    auto pos = bits.find('1');
    if (std::find(moved.begin(), moved.end(), bits) != moved.end())
        pos = bits.find('1', pos + 1);
    if (pos == std::string::npos) throw std::runtime_error("missing distinguished mark");
    return (shift + int(pos) + 1) % 11 == 0;
}
int main(int argc, char** argv) {
    if (argc != 2) { std::cerr << "usage: check_frontier_join FIRST_RING_SELECTED.u32\n"; return 2; }
    std::ifstream input(argv[1], std::ios::binary);
    if (!input) throw std::runtime_error("could not open selected words");
    std::vector<W> blocked(W(1) << 26);
    auto forbid = [&](U x) { blocked[x >> 6] |= W(1) << (x & 63); };
    unsigned char buf[4];
    std::vector<W> witness(W(1) << 26);
    auto select = [&](U x) { witness[x >> 6] |= W(1) << (x & 63); };
    U read = 0, previous = 0;
    while (input.read(reinterpret_cast<char*>(buf), 4)) {
        U x = U(buf[0]) | (U(buf[1]) << 8) | (U(buf[2]) << 16) | (U(buf[3]) << 24);
        if (read && x <= previous) throw std::runtime_error("expected increasing selected words");
        for (auto y : {x << 1, (x << 1) | 1U, x >> 1, (x >> 1) | (1U << 31)})
            if (y != x) forbid(y);
        select(x); previous = x; ++read;
    }
    if (input.gcount() != 0 || read != 3448589) throw std::runtime_error("invalid first-ring data");
    W ordered_words = 0;
    auto include_ordered = [&](auto&& self, U prefix, int pairs) -> void {
        if (pairs < 16) {
            for (U pair : {0U, 1U, 3U}) self(self, (prefix << 2) | pair, pairs + 1);
            return;
        }
        if ((prefix & (prefix + 1U)) == 0 && std::popcount(prefix) % 2) return;
        select(prefix);
        ++ordered_words;
        for (U y : {prefix << 1, (prefix << 1) | 1U, prefix >> 1, (prefix >> 1) | (1U << 31)})
            if (y != prefix) forbid(y);
    };
    include_ordered(include_ordered, 0, 0);
    if (ordered_words != 43046705) throw std::runtime_error("incorrect ordered word count");
    std::array<bool, 2048> use{};
    for (U f = 1; f < 2048; ++f) if (f & 1U) use[f] = first_site_is_cut(f);
    // Exact reconstruction from every m-2 overlap. Each vulnerable column
    // can disappear alone; two disappear together just when two of them
    // are separated by one intermediate bond, including across the wrap.
    auto stable = [&](U strong, U vulnerable) {
        if (!use[strong] || (vulnerable & 1)) return false;
        U pending = vulnerable;
        while (pending) {
            U r = pending & -pending;
            if (!use[strong ^ r]) return false;
            U neighbor = ((r << 2) & block_mask) | (r >> 9);
            if ((vulnerable & neighbor) && !use[strong ^ r ^ neighbor]) return false;
            pending ^= r;
        }
        return true;
    };
    std::array<std::array<signed char, 2048>, 2048> cache;
    for (auto& row:cache) row.fill(-1);
    W necklaces = 0, accepted = 0, shared = 0, rooted = 0, rigid = 0, rigid_rooted = 0;
    for (U a = 1; a < 1024; a += 2) {
        U da = a & ~(a << 1);
        for (U b = a; b < 1024; b += 2) {
            U db = b & ~(b << 1);
            for (U c = a; c < 1024; c += 2) {
                // All three rotations when a is uniquely smallest are represented
                // by exactly one triple. Tied minima choose (a,a,c).
                if (a == c && a < b) continue;
                U dc = c & ~(c << 1), full = da & db & dc;
                U strong = (da & db) | (da & dc) | (db & dc);
                U vulnerable = strong ^ full;
                auto& pass = cache[strong][vulnerable];
                if (pass < 0) pass = stable(strong, vulnerable);
                if (!pass) continue;
                ++necklaces;
                const bool constant = a == b && b == c;
                rooted += constant ? 11 : 33;
                if (!vulnerable) { ++rigid; rigid_rooted += constant ? 11 : 33; }
                const int phase[] = {b < c, c < a, a < b};
                W circle = (W(a) << 22) | (W(b) << 11) | c;
                bool fits = true;
                std::array<U, 16> additions{};
                int members = 0;
                W z = rotate(circle, 1);
                for (int i = 0; i < (constant ? 11 : 33); ++i, z = rotate(z, 1)) {
                    int j = i / 11, t = i % 11;
                    bool selected = (phase[j] ^ (t & 1)) &&
                                    !(t == 10 && phase[j] && phase[(j + 1) % 3]);
                    U word = U(z >> 1);
                    if (selected) {
                        if ((blocked[word >> 6] >> (word & 63)) & 1U) { fits = false; break; }
                        additions.at(members++) = word;
                    }
                }
                if (fits) {
                    if (members != (constant ? 5 : 16)) throw std::runtime_error("nonsharp pattern");
                    for (int j = 0; j < members; ++j) select(additions[j]);
                    ++accepted;
                    if (in_first_ring(circle)) ++shared;
                }
            }
        }
    }
    if (rigid != 9506404 || rigid_rooted != 313707240)
        throw std::runtime_error("disagreement with independent transfer-matrix count");
    W count = 0;
    for (U k = 0; k < witness.size(); ++k) {
        W part = witness[k];
        count += std::popcount(part);
        while (part) {
            U x = (k << 6) | std::countr_zero(part);
            for (auto y : {x << 1, (x << 1) | 1U})
                if (x != y && ((witness[y >> 6] >> (y & 63)) & 1U))
                    throw std::runtime_error("selected shift-neighbors");
            part &= part - 1;
        }
    }
    std::cout << "globally independent selected words " << count << "\n";
    std::cout << "eligible " << necklaces << ", rooted " << rooted << ", retained " << accepted
              << ", retained also in first ring " << shared
              << ", simultaneous total " << 265320 + accepted - shared << "\n";
}
