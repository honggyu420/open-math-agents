// Recover the descent bitmap from a circular threshold assignment.
// Usage: decode_sector_selector m search_stem bitmap.bits [--check-deletions]
// Binary search intermediates are little-endian. The final bitmap is portable.
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;

template <class T> T read_one(std::istream &in) {
  T x;
  if (!in.read(reinterpret_cast<char *>(&x), sizeof(x)))
    throw std::runtime_error("truncated input");
  return x;
}

static std::vector<unsigned char> load_truth(const std::string &path) {
  std::ifstream in(path);
  std::string line;
  if (!std::getline(in, line) || line != "s SATISFIABLE")
    throw std::runtime_error("missing SAT witness");
  std::vector<unsigned char> truth(1, 0);
  while (std::getline(in, line)) {
    if (line.empty() || line[0] != 'v')
      continue;
    const char *p = line.c_str() + 1;
    while (*p) {
      char *next;
      long x = std::strtol(p, &next, 10);
      if (next == p)
        break;
      p = next;
      if (!x)
        continue;
      auto index = static_cast<size_t>(std::abs(x));
      if (index >= truth.size())
        truth.resize(index + 1, 0);
      if (truth[index])
        throw std::runtime_error("duplicate SAT literal");
      truth[index] = x > 0 ? 2 : 1;
    }
  }
  return truth;
}

int main(int argc, char **argv) {
  try {
    if (argc != 4 && argc != 5)
      throw std::runtime_error(
          "expected m, solver stem, output bitmap, optional --check-deletions");
    const int m = std::stoi(argv[1]);
    const std::string stem = argv[2];
    const bool audit = argc == 5;
    if (audit && std::string(argv[4]) != "--check-deletions")
      throw std::runtime_error("unknown option");
    if (m < 5 || m > 43 || !(m % 2))
      throw std::runtime_error("supported odd lengths are 5 through 43");
    const Word full = (Word(1) << m) - 1, visible = (Word(1) << (m - 2)) - 1;
    const auto rotate = [&](Word d, int k) {
      return ((d >> k) | (d << (m - k))) & full;
    };
    std::ifstream eq(stem + ".equiv", std::ios::binary | std::ios::ate);
    if (!eq || eq.tellg() % 4)
      throw std::runtime_error("missing threshold map");
    std::vector<std::int32_t> remap(size_t(eq.tellg()) / 4);
    eq.seekg(0);
    if (!eq.read(reinterpret_cast<char *>(remap.data()), remap.size() * 4))
      throw std::runtime_error("threshold map read failed");
    auto truth = load_truth(stem + ".sol");
    std::ifstream keys(stem + ".keys", std::ios::binary | std::ios::ate);
    if (!keys || keys.tellg() % 24)
      throw std::runtime_error("invalid necklace records");
    const size_t count = size_t(keys.tellg()) / 24;
    keys.seekg(0);
    std::vector<Word> masks(count);
    std::vector<unsigned char> leaders(count);
    for (size_t i = 0; i < count; ++i) {
      masks[i] = read_one<Word>(keys);
      Word bits = read_one<Word>(keys);
      int cut = read_one<std::uint32_t>(keys);
      auto start = read_one<std::uint32_t>(keys);
      bool ended = false;
      int selected = 0;
      for (int k = 1; k < std::popcount(bits); ++k) {
        int lit = remap.at(start + k);
        auto value = truth.at(std::abs(lit));
        if (!value)
          throw std::runtime_error("incomplete witness");
        if ((lit > 0) == (value == 2)) {
          if (ended)
            throw std::runtime_error("nonmonotone thresholds");
          selected = k;
        } else
          ended = true;
      }
      for (int k = 0; k < selected; k++)
        bits &= bits - 1;
      if (!bits)
        throw std::runtime_error("empty sector");
      int t = (std::countr_zero(bits) + cut) % m;
      int mark = (2 * m - 2 * t) % m;
      if (!(masks[i] & (Word(1) << mark)))
        throw std::runtime_error("leader outside necklace");
      leaders[i] = mark;
    }
    size_t capacity = 1;
    while (capacity * 0.72 < count)
      capacity *= 2;
    std::vector<std::uint32_t> slots(capacity);
    auto slot = [&](Word mask) {
      Word hash = mask;
      hash ^= hash >> 30;
      hash *= 0xbf58476d1ce4e5b9ULL;
      hash ^= hash >> 27;
      hash *= 0x94d049bb133111ebULL;
      hash ^= hash >> 31;
      size_t pos = hash & (capacity - 1);
      while (slots[pos] && masks[slots[pos] - 1] != mask)
        pos = (pos + 1) & (capacity - 1);
      return pos;
    };
    for (size_t i = 0; i < count; i++)
      slots[slot(masks[i])] = i + 1;
    auto leader_of = [&](Word mask) {
      Word best = mask;
      int offset = 0;
      for (Word k = mask; k; k &= k - 1) {
        int j = std::countr_zero(k);
        Word candidate = rotate(mask, j);
        if (candidate < best) {
          best = candidate;
          offset = j;
        }
      }
      auto index = slots[slot(best)];
      if (!index)
        throw std::runtime_error("missing deletion necklace");
      return (leaders[index - 1] + offset) % m;
    };
    std::array<Word, 48> fib{};
    fib[1] = 1;
    for (size_t i = 2; i < fib.size(); i++)
      fib[i] = fib[i - 2] + fib[i - 1];
    std::array<std::array<Word, 2048>, 4> ranks{};
    for (int i = 0; i < 4; i++)
      for (int k = 1; k < 2048; k++)
        ranks[i][k] = ranks[i][k & (k - 1)] +
                      fib[2 + 11 * i + std::countr_zero(unsigned(k))];
    std::vector<unsigned char> bytes((fib[m] + 7) / 8);
    Word seen = 0, checks = 0;
    for (size_t i = 0; i < count; i++) {
      Word mask = masks[i];
      int a = leaders[i], defect = (a + m - 1) % m;
      if (!std::has_single_bit(mask)) {
        int b = leader_of(mask ^ (Word(1) << a));
        if (((b - a + m) % m) % 2 == 0)
          defect = (a + 1) % m;
        if (audit)
          for (Word k = mask ^ (Word(1) << a); k; k &= k - 1) {
            int j = std::countr_zero(k);
            int after = leader_of(mask ^ (Word(1) << j));
            ++checks;
            if (((a - j + m) % m) % 2 != ((after - j + m) % m) % 2)
              throw std::runtime_error("failed selector deletion for mask " +
                                       std::to_string(mask));
          }
      }
      Word v = rotate(mask, 1);
      for (int j = 0; j < m; j++, v = rotate(v, 1)) {
        if (v & ~visible)
          continue;
        ++seen;
        if (!(((j - defect - 1 + m) % m) % 2))
          continue;
        Word rank = ranks[0][v & 2047] + ranks[1][(v >> 11) & 2047] +
                    ranks[2][(v >> 22) & 2047] + ranks[3][v >> 33];
        bytes[rank / 8] |= 1u << (rank % 8);
      }
    }
    if (seen + 1 != fib[m])
      throw std::runtime_error("incomplete coverage of linear masks");
    std::ofstream out(argv[3], std::ios::binary);
    if (!out.write(reinterpret_cast<const char *>(bytes.data()), bytes.size()))
      throw std::runtime_error("bitmap write failed");
    std::cout << count << " necklace leaders, " << seen
              << " nonempty linear masks, " << checks
              << " direct deletion tests\n";
  } catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
  }
}
