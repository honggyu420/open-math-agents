// Build a prime-circle selector CNF and the metadata needed to decode its
// witness. See sector-selectors.md for the reduction and reproduction commands.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

using U = uint64_t;
struct Row {
  U mask, choices;
  uint32_t start;
};
struct Entry {
  int b, c, order, major, minor;
};
static const Entry table[] = {
    // The 75 entries from prime-selector-five-table.json.
    {0, 0, 1, 4, 2},  {0, 1, 0, 4, 1},  {0, 1, 1, 4, 2},  {0, 2, 0, 5, 1},
    {0, 2, 1, 5, 2},  {0, 3, 0, 6, 1},  {0, 3, 1, 9, 1},  {0, 4, 0, 9, 2},
    {0, 4, 1, 16, 0}, {0, 5, 0, 16, 0}, {0, 5, 1, 16, 0}, {0, 6, 0, 16, 0},
    {0, 6, 1, 16, 0}, {0, 7, 0, 16, 0}, {0, 7, 1, 16, 0}, {0, 8, 0, 16, 0},
    {0, 8, 1, 16, 0}, {0, 9, 0, 16, 0}, {0, 9, 1, 16, 0}, {1, 1, 1, 4, 2},
    {1, 2, 0, 5, 1},  {1, 2, 1, 5, 2},  {1, 3, 0, 6, 1},  {1, 3, 1, 6, 2},
    {1, 4, 0, 7, 1},  {1, 4, 1, 13, 1}, {1, 5, 0, 10, 2}, {1, 5, 1, 16, 0},
    {1, 6, 0, 16, 0}, {1, 6, 1, 16, 0}, {1, 7, 0, 16, 0}, {1, 7, 1, 16, 0},
    {1, 8, 0, 16, 0}, {1, 8, 1, 16, 0}, {1, 9, 0, 16, 0}, {1, 9, 1, 16, 0},
    {2, 2, 1, 5, 2},  {2, 3, 0, 6, 1},  {2, 3, 1, 6, 2},  {2, 4, 0, 7, 1},
    {2, 4, 1, 7, 2},  {2, 5, 0, 8, 1},  {2, 5, 1, 12, 0}, {2, 6, 0, 11, 1},
    {2, 6, 1, 16, 0}, {2, 7, 0, 16, 0}, {2, 7, 1, 16, 0}, {2, 8, 0, 16, 0},
    {2, 8, 1, 16, 0}, {2, 9, 0, 16, 0}, {2, 9, 1, 16, 0}, {3, 3, 1, 6, 2},
    {3, 4, 0, 7, 0},  {3, 4, 1, 7, 0},  {3, 5, 0, 7, 0},  {3, 5, 1, 7, 0},
    {3, 6, 0, 7, 0},  {3, 6, 1, 9, 2},  {3, 7, 0, 10, 1}, {3, 7, 1, 9, 0},
    {3, 8, 0, 9, 0},  {3, 8, 1, 13, 2}, {3, 9, 0, 16, 0}, {3, 9, 1, 16, 0},
    {4, 4, 1, 7, 1},  {4, 5, 0, 8, 1},  {4, 5, 1, 8, 2},  {4, 6, 0, 9, 0},
    {4, 6, 1, 9, 0},  {4, 7, 0, 9, 0},  {4, 7, 1, 10, 2}, {4, 8, 0, 11, 1},
    {4, 8, 1, 9, 1},  {4, 9, 0, 9, 1},  {4, 9, 1, 14, 2},
};
int main(int argc, char **argv) {
  if (argc != 4) {
    std::cerr << "usage: sector_search PRIME MAX_MARKS OUTPUT_STEM\n";
    return 1;
  }
  const int m = std::atoi(argv[1]), limit = std::atoi(argv[2]);
  if (m < 7 || m > 43 || (m % 2) == 0 || limit < 1 || limit > m / 2) {
    std::cerr << "expected prime 7 through 43 and 1 <= MAX_MARKS <= PRIME/2\n";
    return 1;
  }
  for (int k = 3; k * k <= m; k += 2)
    if (m % k == 0) {
      std::cerr << "a prime circumference is required\n";
      return 1;
    }
  const std::string stem = argv[3];
  const U full = (U(1) << m) - 1;
  auto ror = [&](U a, int t) { return ((a >> t) | (a << (m - t))) & full; };
  auto rol = [&](U a, int t) { return ((a << t) | (a >> (m - t))) & full; };
  auto least = [&](U a) {
    U best = a;
    int offs = 0;
    for (U k = a; k; k &= k - 1) {
      int t = std::countr_zero(k);
      U v = ror(a, t);
      if (v < best) {
        best = v;
        offs = t;
      }
    }
    return std::pair(best, offs);
  };
  std::array<U, 56> odd{};
  for (int j = 0; j < m; j++)
    for (int i = 0; i < m; i++)
      if ((i - j + m) % m % 2)
        odd[j] |= U(1) << i;
  int cutoff[15][15][2];
  for (auto &a : cutoff)
    for (auto &b : a)
      for (int &k : b)
        k = 48;
  for (auto t : table)
    cutoff[t.b][t.c][t.order] = 3 * t.major + t.minor;
  auto lower = [&](const int *d, int k, const int *oddidx, int s) {
    int begin =
        oddidx[s - 1]; // start immediately after an odd gap, at the lowest such
                       // block-start in cyclic order after wrapping
    std::array<int, 55> x{};
    std::array<int, 6> end{};
    int count = 0;
    for (int j = 0; j < k; j++) {
      int a = (begin + j) % k;
      x[j] = d[a] + ((begin + j >= k) ? m : 0);
      int delta = (d[(a + 1) % k] - d[a] + m) % m;
      if (k == 1)
        delta = m;
      if (delta % 2)
        end[count++] = j;
    }
    if (count != s)
      throw std::runtime_error("bad block count");
    if (s == 1) {
      for (int j = 0; j < k; j++)
        if (3 * x[j] > 3 * x[k - 1] - 2 * m)
          return x[j] % m;
    }
    int w = 0;
    for (int t = 1; t < 3; t++)
      if (3 * x[end[t]] - t * m > 3 * x[end[w]] - w * m)
        w = t;
    int r = x[end[w]], b = (x[end[(w + 1) % 3]] - r + m) % m,
        c = (x[end[(w + 2) % 3]] - r + m) % m;
    int cb = 15 * b / m, cc = 15 * c / m, rb = 15 * b % m, rc = 15 * c % m;
    int start = w ? end[w - 1] + 1 : 0;
    for (int t = start; t < end[w]; t++) {
      int z = x[t] - r, y = m + z;
      if (3 * c - 2 * m > 3 * b - m && 3 * z <= 3 * c - 2 * m)
        continue;
      int ry = 15 * y % m;
      if (3 * (15 * y / m) + (rb < ry) + (rc < ry) >= cutoff[cb][cc][rb < rc])
        return x[t] % m;
    }
    return r % m;
  };
  // Enumerate one representative per necklace with no adjacent marks.
  std::vector<Row> rows;
  std::array<int, 56> digits{};
  auto visit = [&](auto &&self, int j, int period, U mask, int weight) -> void {
    if (j == m + 1) {
      if (!weight || m % period || (digits[1] && digits[m]))
        return;
      std::array<int, 55> d{}, oi{};
      int k = 0, s = 0;
      for (U a = mask; a; a &= a - 1)
        d[k++] = std::countr_zero(a);
      for (int i = 0; i < k; i++) {
        int delta = (d[(i + 1) % k] - d[i] + m) % m;
        if (k == 1)
          delta = m;
        if (delta % 2)
          oi[s++] = (i + 1) % k;
      }
      U choices = s < 5 ? (U(1) << lower(d.data(), k, oi.data(), s)) : mask;
      rows.push_back({mask, choices, 0});
      return;
    }
    int old = digits[j - period];
    if (!old || (!digits[j - 1] && weight < limit)) {
      digits[j] = old;
      self(self, j + 1, period, 2 * mask + old, weight + old);
    }
    if (!old && !digits[j - 1] && weight < limit) {
      digits[j] = 1;
      self(self, j + 1, j, 2 * mask + 1, weight + 1);
    }
  };
  visit(visit, 1, 1, 0, 0);
  std::cerr << "m=" << m << " rows=" << rows.size() << std::endl;
  size_t hs = 1;
  while (hs * 0.72 < rows.size())
    hs *= 2;
  std::vector<uint32_t> hash(hs);
  auto slot = [&](U v) {
    U k = v;
    k ^= k >> 30;
    k *= 0xbf58476d1ce4e5b9ull;
    k ^= k >> 27;
    k *= 0x94d049bb133111ebull;
    k ^= k >> 31;
    size_t z = k & (hs - 1);
    while (hash[z] && rows[hash[z] - 1].mask != v)
      z = (z + 1) & (hs - 1);
    return z;
  };
  for (unsigned i = 0; i < rows.size(); i++)
    hash[slot(rows[i].mask)] = i + 1;
  // Store the smaller necklace and its rotation for each nontrivial deletion.
  std::vector<uint32_t> edges;
  for (auto &row : rows) {
    row.start = edges.size();
    if (std::has_single_bit(row.choices))
      continue;
    for (U k = row.mask; k; k &= k - 1) {
      U del = k & -k;
      auto [key, off] = least(row.mask ^ del);
      unsigned parentslot = hash[slot(key)];
      if (parentslot > (1u << 26))
        throw std::runtime_error("edge index out of range");
      if (!parentslot)
        throw std::runtime_error("missing parent");
      edges.push_back(((parentslot - 1) << 6) | off);
    }
  }
  std::cerr << "edges=" << edges.size() << std::endl;
  std::vector<U> startDomain;
  for (auto &r : rows)
    startDomain.push_back(r.choices);
  // Remove unsupported leaders in both directions until every edge has support.
  for (int pass = 0;; pass++) {
    uint64_t pruned = 0;
    for (size_t i0 = 0; i0 < rows.size(); i0++) {
      size_t i = pass % 2 ? rows.size() - 1 - i0 : i0;
      auto &r = rows[i];
      if (std::has_single_bit(startDomain[i]))
        continue;
      unsigned edge = r.start;
      for (U k = r.mask; k; k &= k - 1, edge++) {
        int j = std::countr_zero(k);
        U mark = U(1) << j;
        uint32_t e = edges[edge];
        auto &parent = rows[e >> 6];
        unsigned off = e & 63;
        U B = rol(parent.choices, off);
        bool yes = (B & odd[j]) != 0, no = (B & ~odd[j]) != 0;
        U prev = r.choices;
        if (!yes)
          r.choices &= ~odd[j];
        if (!no)
          r.choices &= (odd[j] | mark);
        if (!r.choices) {
          std::cerr << "no domain " << r.mask << " at " << pass << "\n";
          return 2;
        }
        pruned += std::popcount(prev ^ r.choices);
        if (r.choices & mark)
          continue;
        U old = parent.choices;
        if (!(r.choices & odd[j]))
          parent.choices &= ~ror(odd[j], off);
        if (!(r.choices & ~odd[j]))
          parent.choices &= ror(odd[j], off);
        if (!parent.choices) {
          std::cerr << "empty lower domain\n";
          return 2;
        }
        pruned += std::popcount(old ^ parent.choices);
      }
    }
    std::cerr << "pass " << pass << " pruned " << pruned << std::endl;
    if (!pruned)
      break;
  }
  // A row stores the angular positions after cutting at its largest empty gap.
  struct Sector {
    U bits;
    unsigned cut, start;
  };
  std::vector<Sector> sectors(rows.size());
  int vars = 0;
  for (size_t i = 0; i < rows.size(); i++) {
    auto c = rows[i].choices;
    U z = 0;
    for (U a = c; a; a &= a - 1)
      z |= U(1) << (std::countr_zero(a) * (m / 2) % m);
    int first = std::countr_zero(z), prev = first, gap = 0, cut = first;
    for (U a = z & (z - 1); a; a &= a - 1) {
      int j = std::countr_zero(a);
      if (j - prev > gap) {
        gap = j - prev;
        cut = j;
      }
      prev = j;
    }
    if (first + m - prev > gap)
      cut = first;
    sectors[i] = {ror(z, cut), (unsigned)cut, (unsigned)vars};
    vars += std::popcount(z) - 1;
  }
  // Intersect a circular halfspace with a linearly ordered candidate domain.
  struct Pred {
    int lo[2], hi[2], n = 0;
  };

  auto part = [&](const Sector &s, int j, bool pos) {
    int start = (j * (m / 2) + (pos ? 1 : 1 + (m / 2)) - s.cut + m) % m;
    Pred p;
    auto piece = [&](int a, int end) {
      U left = (U(1) << a) - 1, right = (U(1) << end) - 1;
      int lo = std::popcount(s.bits & left), hi = std::popcount(s.bits & right);
      if (lo == hi)
        return;
      if (p.n && p.hi[p.n - 1] == lo) {
        p.hi[p.n - 1] = hi;
        return;
      }
      p.lo[p.n] = lo;
      p.hi[p.n] = hi;
      p.n++;
    };
    if (start + m / 2 <= m)
      piece(start, start + m / 2);
    else {
      piece(0, start + m / 2 - m);
      piece(start, m);
    }
    return p;
  };
  struct Clause {
    int a[4], n = 0;
    void put(int x) { a[n++] = x; }
  };
  auto make = [&](const Sector &s, int lo, int hi, Clause &c) {
    if (lo)
      c.put(-int(s.start + lo));
    if (hi < std::popcount(s.bits))
      c.put(s.start + hi);
  };
  std::vector<int> links(vars + 1);
  std::iota(links.begin(), links.end(), 0);
  std::vector<uint8_t> height(vars + 1);
  auto find = [&](auto &&self, int x) -> int {
    if (x < 0)
      return -self(self, -x);
    if (links[x] == x)
      return x;
    return links[x] = self(self, links[x]);
  };
  auto unite = [&](int a, int b) {
    int root = find(find, a), other = find(find, b);
    if (root == other)
      return;
    if (root == -other)
      throw std::runtime_error("sector contradiction");
    if (height[std::abs(root)] < height[std::abs(other)])
      std::swap(root, other);
    links[std::abs(other)] = other < 0 ? -root : root;
    if (height[std::abs(root)] == height[std::abs(other)])
      ++height[std::abs(root)];
  };
  std::vector<int> remap(vars + 1);
  std::vector<uint64_t> bins;
  std::vector<std::array<int, 4>> big;
  auto encode = [](int x) { return uint32_t(2 * std::abs(x) + (x < 0)); };
  auto emit = [&](Clause c) {
    int kk = 0;
    for (int i = 0; i < c.n; i++) {
      int x = c.a[i];
      x = x > 0 ? remap[x] : -remap[-x];
      bool duplicate = false;
      for (int t = 0; t < kk; t++) {
        if (c.a[t] == -x)
          return;
        if (c.a[t] == x)
          duplicate = true;
      }
      if (!duplicate)
        c.a[kk++] = x;
    }
    if (kk == 0)
      throw std::runtime_error("empty after quotient");
    if (kk <= 2) {
      uint32_t a = encode(c.a[0]), b = encode(c.a[kk - 1]);
      if (a > b)
        std::swap(a, b);
      bins.push_back((U(a) << 32) | b);
    } else {
      std::array<int, 4> v{};
      for (int j = 0; j < kk; j++)
        v[j] = c.a[j];
      std::sort(v.begin(), v.end());
      big.push_back(v);
    }
  };
  // First merge exact signed threshold equalities, then emit and deduplicate
  // clauses.
  int compact = 0;
  for (int pass = 0; pass < 2; pass++) {
    for (size_t i = 0; i < rows.size(); i++) {
      auto &r = rows[i];
      auto &s = sectors[i];
      int d = std::popcount(r.choices);
      if (d <= 1)
        continue;
      if (pass)
        for (int j = 1; j < d - 1; j++) {
          Clause c;
          c.put(-int(s.start + j + 1));
          c.put(s.start + j);
          emit(c);
        }
      unsigned edge = r.start;
      for (U kk = r.mask; kk; kk &= kk - 1, edge++) {
        int j = std::countr_zero(kk);
        auto e = edges[edge];
        unsigned pi = e >> 6, off = e & 63;
        if (std::has_single_bit(rows[pi].choices))
          continue;
        const auto &t = sectors[pi];
        Clause cs[8];
        unsigned nc = 0;
        for (int pos = 0; pos < 2; pos++) {
          auto a = part(s, j, pos);
          auto b = part(t, (j + m - off) % m, !pos);
          for (int u = 0; u < a.n; u++)
            for (int v = 0; v < b.n; v++) {
              auto &c = cs[nc++];
              make(s, a.lo[u], a.hi[u], c);
              make(t, b.lo[v], b.hi[v], c);
            }
        }
        if (!pass) {
          if (nc == 2 && cs[0].n == 2 && cs[1].n == 2 &&
              cs[0].a[0] == -cs[1].a[0] && cs[0].a[1] == -cs[1].a[1])
            unite(cs[0].a[0], -cs[0].a[1]);
        } else
          for (unsigned z = 0; z < nc; z++)
            emit(cs[z]);
      }
    }
    if (!pass) {
      for (int k = 1; k <= vars; k++) {
        int root = std::abs(find(find, k));
        if (!remap[root])
          remap[root] = ++compact;
      }
      for (int k = 1; k <= vars; k++) {
        int v = find(find, k);
        remap[k] = (v < 0 ? -1 : 1) * remap[std::abs(v)];
      }
      std::cerr << "sector variables " << vars << " merged to " << compact
                << std::endl;
    }
  }
  std::sort(bins.begin(), bins.end());
  bins.erase(std::unique(bins.begin(), bins.end()), bins.end());
  std::sort(big.begin(), big.end());
  big.erase(std::unique(big.begin(), big.end()), big.end());
  std::cerr << "binary " << bins.size() << " large " << big.size() << std::endl;
  FILE *f = fopen((stem + ".cnf").c_str(), "w");
  if (!f)
    throw std::runtime_error("cannot open CNF");
  fprintf(f, "p cnf %d %llu\n", compact,
          (unsigned long long)(bins.size() + big.size()));
  auto decode = [](uint32_t a) { return int(a >> 1) * (a & 1 ? -1 : 1); };
  for (U v : bins) {
    auto a = decode(v >> 32), b = decode(uint32_t(v));
    if (a == b)
      fprintf(f, "%d 0\n", a);
    else
      fprintf(f, "%d %d 0\n", a, b);
  }
  for (auto &v : big) {
    for (int x : v)
      if (x)
        fprintf(f, "%d ", x);
    fprintf(f, "0\n");
  }
  fclose(f);
  std::ofstream keys(stem + ".keys", std::ios::binary);
  for (size_t i = 0; i < rows.size(); i++) {
    auto &r = rows[i];
    auto &s = sectors[i];
    keys.write((char *)&r.mask, 8);
    keys.write((char *)&s.bits, 8);
    keys.write((char *)&s.cut, 4);
    keys.write((char *)&s.start, 4);
  }
  std::ofstream eq(stem + ".equiv", std::ios::binary);
  eq.write((char *)remap.data(), remap.size() * sizeof(int));
  if (!eq || !keys)
    throw std::runtime_error("could not write search metadata");
}
