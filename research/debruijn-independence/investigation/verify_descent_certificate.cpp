// Verify an even-order simple de Bruijn independent set given by its descent mask.
// Usage: verify_descent_certificate EVEN_ORDER RAW_FIBONACCI_BITMAP
// Bit j denotes a descent between symbols j and j+1 (zero-based). The bit for
// a nonempty mask M is indexed by sum_{j in M} F_{j+2} in the input bitmap.
// Rank zero and the final byte's padding bits have no effect on the result.
//
// On a circular descent mask of primitive period p, rotate the omitted site
// through all p positions. At least two total marks leave a nonempty visible
// mask at every site. One total mark instead requires the m-1 possible run
// lengths; the two constant circles are handled explicitly. Every shift between
// distinct n-words occurs at consecutive omissions on a binary (n+1)-circle.
//
// If q=m/p, let L be the product of (g-1) over the cyclic gaps g of one
// primitive mask block. This counts the possible positions of the ascent in
// each gap. A binary lift is a necklace of q letters from an alphabet of size
// L. A primitive lift with decoration period e contributes e(p-1)/2 selected
// windows against a bound (ep-1)/2. Summing (e-1)/2 over lifts and dividing
// by two for the two completions of each word gives a deficit of
// (L^q - N_L(q))/4, where N_L(q) is the number of length-q necklaces. Thus
// every accepted bitmap at prime m attains the necklace bound. The weighted
// count over linear masks independently checks the size at every m.
//
// Small examples (raw hexadecimal bitmap; selected / bound / deficit):
// order 4: 04 gives 7 / 7 / 0; order 8: e4e01e0c00 gives 113 / 114 / 1.
// In the latter case the sole repeated mask has period 3 and gap 3; its
// alphabet of size 2 gives (2^3 - N_2(3))/4 = 1.
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using U64 = std::uint64_t;

static U64 power(U64 base, int exponent) {
    U64 value = 1;
    for (int i = 0; i < exponent; ++i) value *= base;
    return value;
}

static U64 necklace_count(U64 alphabet, int length) {
    U64 sum = 0;
    for (int i = 0; i < length; ++i) sum += power(alphabet, std::gcd(i, length));
    return sum / length;
}

class Verifier {
    int n, m;
    U64 low_mask;
    std::array<U64, 46> fib{};
    static constexpr int chunk = 11;
    std::array<std::array<U64, 1 << chunk>, 4> ranks{};
    std::array<int, 45> symbol{};
    std::vector<unsigned char> bytes;
    U64 linear_count = 0, volume = 2, binary_necklaces = 2;
    U64 multidescent_masks = 0, repeated_masks = 0, loss_times_four = 0;

    bool selected_rank(U64 rank) const { return (bytes[rank / 8] >> (rank % 8)) & 1; }

    bool selected_mask(U64 mask) const {
        constexpr U64 part = (1 << chunk) - 1;
        U64 rank = ranks[0][mask & part] + ranks[1][(mask >> chunk) & part]
                 + ranks[2][(mask >> (2*chunk)) & part] + ranks[3][mask >> (3*chunk)];
        return selected_rank(rank);
    }

    // Mark j is the last descent. For fixed positions j1<...<jk the word has
    // j1+1 possible leading zero counts, n-1-jk possible trailing one counts,
    // and (next-prev-1) possible ascents in each internal interval.
    void count_linear(int last, U64 rank, U64 prefix_choices) {
        if (selected_rank(rank)) linear_count += prefix_choices * (n-1-last);
        for (int j = last+2; j < n-1; ++j)
            count_linear(j, rank + fib[j+2], prefix_choices * (j-last-1));
    }

    [[noreturn]] void fail_circle(U64 mask, int period, const std::string& why) const {
        throw std::runtime_error("circular descent mask " + std::to_string(mask)
                                 + ", period " + std::to_string(period) + ": " + why);
    }

    void check_pattern(U64 mask, int period, int ones = -1) const {
        // The window after omission i starts at i+1 and has m-2 interior bonds.
        // A one-mark mask is anchored with its 1->0 bond at m-1; then the last
        // 'ones' sites, ending at m-1, are exactly the ones of the binary circle.
        U64 rotated = (mask >> 1) | ((mask & 1) << (m-1));
        bool first = false, prev = false;
        int count = 0;
        for (int i = 0; i < period; ++i) {
            U64 window = rotated & low_mask;
            bool member;
            if (window) member = selected_mask(window);
            else {
                if (ones < 1) fail_circle(mask, period, "unexpected empty visible mask");
                int weight = ones - int(i >= m-ones);
                member = weight % 2 == 0;
            }
            if (member && prev) fail_circle(mask, period, "consecutive selections at omission " + std::to_string(i));
            if (i == 0) first = member;
            count += member;
            prev = member;
            rotated = (rotated >> 1) | ((rotated & 1) << (m-1));
        }
        if (prev && first) fail_circle(mask, period, "consecutive selections across cyclic boundary");
        if (count != (period-1)/2) fail_circle(mask, period, "selected " + std::to_string(count) + " omissions");
    }

    void circle(int period) {
        U64 mask = 0;
        for (int i = 0; i < m; ++i) mask |= U64(symbol[i+1]) << i;
        if (!mask) return;  // Both constant binary words are selected in the simple convention.
        const int q = m / period;
        U64 alphabet = 1;
        int first = -1, last = -1;
        for (int i = 0; i < period; ++i) if (symbol[i+1]) {
            if (first < 0) first = i;
            else alphabet *= i-last-1;
            last = i;
        }
        alphabet *= period+first-last-1;
        // Each primitive gap block is decorated in 'alphabet' ways. Rotations
        // preserving the mask act by cyclic shift on the q decorations.
        const U64 decorations = power(alphabet, q);
        const U64 lifts = necklace_count(alphabet, q);
        volume += period * decorations;
        binary_necklaces += lifts;
        if (std::has_single_bit(mask)) {
            for (int ones = 1; ones < m; ++ones) check_pattern(U64(1) << (m-1), m, ones);
        } else {
            ++multidescent_masks;
            check_pattern(mask, period);
            if (q > 1) {
                ++repeated_masks;
                loss_times_four += decorations-lifts;
            }
        }
    }

    // Standard necklace-prefix recursion: copying the next periodic symbol
    // preserves the candidate period; choosing a greater symbol resets it.
    // Pruning adjacent ones (including the wrap) is invariant under rotations.
    void necklaces(int pos, int period) {
        if (pos > m) {
            if (m % period == 0 && !(symbol[1] && symbol[m])) circle(period);
            return;
        }
        int lo = symbol[pos-period];
        for (int bit = lo; bit <= 1; ++bit) {
            if (bit && pos > 1 && symbol[pos-1]) continue;
            symbol[pos] = bit;
            necklaces(pos+1, bit == lo ? period : pos);
        }
    }

public:
    Verifier(int order, const char* filename) : n(order), m(order+1), low_mask((U64(1) << (order-1))-1) {
        fib[1] = 1;
        for (size_t i = 2; i < fib.size(); ++i) fib[i] = fib[i-1]+fib[i-2];
        const U64 size = (fib[m]+7)/8;
        std::ifstream input(filename, std::ios::binary | std::ios::ate);
        if (!input || input.tellg() != static_cast<std::streamoff>(size))
            throw std::runtime_error("expected a raw bitmap of " + std::to_string(size) + " bytes");
        bytes.resize(size);
        input.seekg(0);
        if (!input.read(reinterpret_cast<char*>(bytes.data()), size)) throw std::runtime_error("bitmap read failed");
        for (int k = 0; k < 4; ++k) for (unsigned v = 1; v < (1 << chunk); ++v)
            ranks[k][v] = ranks[k][v & (v-1)] + fib[k*chunk+std::countr_zero(v)+2];
    }

    void run() {
        // All powers and Burnside numerators are at most m*2^m (m <= 43).
        linear_count = n/2+1;  // Nondecreasing words of even weight, constants included.
        for (int j = 0; j < n-1; ++j) count_linear(j, fib[j+2], j+1);
        necklaces(1,1);
        if (volume != (U64(1) << m) || binary_necklaces != necklace_count(2,m))
            throw std::runtime_error("binary lift counts disagree with Burnside");
        const U64 upper = (U64(1) << (n-1)) - binary_necklaces/4 + 1;
        if (loss_times_four % 4 || linear_count + loss_times_four/4 != upper)
            throw std::runtime_error("weighted word count disagrees with the periodic-mask deficit");
        std::cout << "order " << n << ", verified independent set of " << linear_count
                  << ", necklace upper bound " << upper << ", deficit " << loss_times_four/4
                  << "\n" << multidescent_masks << " circular masks with at least two descents, "
                  << repeated_masks << " with shorter period, " << binary_necklaces
                  << " binary necklaces accounted for\n";
    }
};

int main(int argc, char** argv) {
    try {
        if (argc != 3) throw std::runtime_error("usage: verify_descent_certificate EVEN_ORDER RAW_FIBONACCI_BITMAP");
        size_t end = 0;
        int n = std::stoi(argv[1], &end);
        if (argv[1][end] || n < 2 || n > 42 || n%2) throw std::runtime_error("expected an even order from 2 through 42");
        Verifier(n, argv[2]).run();
    } catch (const std::exception& err) {
        std::cerr << err.what() << '\n'; return 1;
    }
}
