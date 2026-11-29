// Verify a binary de Bruijn independent-set bitmap and the even necklace bound.
// Bits are stored least-significant first, in increasing binary word order.
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

int main(int argc, char **argv) {
    if (argc < 3 || argc > 4) return 1;
    const int n = std::stoi(argv[1]);
    const bool loops = argc == 4 && std::string(argv[3]) == "--loops-retained";
    if (n < 4 || n > 32 || n % 2 || (argc == 4 && !loops)) return 1;
    const uint64_t size = uint64_t(1) << n;
    std::ifstream input(argv[2], std::ios::binary | std::ios::ate);
    if (!input || input.tellg() != static_cast<std::streamoff>(size / 8)) {
        std::cerr << "Wrong bitmap length\n";
        return 1;
    }
    std::vector<unsigned char> bits(size / 8);
    input.seekg(0);
    if (!input.read(reinterpret_cast<char*>(bits.data()), bits.size())) return 1;
    auto contains = [&](uint64_t x) { return (bits[x/8] >> (x%8)) & 1; };
    uint64_t selected = 0;
    for (uint64_t i = 0; i < bits.size(); ++i) {
        unsigned pending = bits[i];
        selected += std::popcount(pending);
        while (pending != 0) {
            const uint64_t x = 8*i + std::countr_zero(pending);
            pending &= pending - 1;
            const uint64_t head = (2*x) & (size-1);
            for (const uint64_t y : {head, head+1}) {
                if ((x != y || loops) && contains(y)) {
                    std::cerr << "Selected arc " << x << " -> " << y << '\n';
                    return 1;
                }
            }
        }
    }
    uint64_t numerator = 0;
    for (int i = 0; i <= n; ++i)
        numerator += uint64_t(1) << std::gcd(i, n+1);
    const uint64_t necklaces = numerator/(n+1);
    const uint64_t target = size/2 - necklaces/4 + (loops ? 0 : 1);
    std::cout << "order " << n << ", selected " << selected << ", upper bound " << target
              << ", verified " << 2*selected << " shift arcs\n";
    return selected != target;
}
