// Verify all prescribed terminal pairs by adding attainable *absolute* edge
// costs on disjoint paths. All states are explicit vectors of residues.
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>

using Order = std::vector<int>;

struct Ring {
    int p, modulus;
    std::vector<int> inv;

    explicit Ring(int prime) : p(prime), modulus(p * p), inv(p) {
        for (int x = 1; x < p; ++x) {
            int k = 1;
            while (static_cast<long long>(k) * x % modulus != 1) ++k;
            inv[x] = k;
        }
    }
    int edge(int x, int y) const {
        return static_cast<long long>(inv[x]) * inv[y] % modulus;
    }
    int cycle_sum(const Order& order) const {
        int cost = edge(order.back(), order.front());
        for (size_t i = 1; i < order.size(); ++i) cost += edge(order[i - 1], order[i]);
        return cost % modulus;
    }
    Order costs(const Order& order, bool cycle) const {
        int n = static_cast<int>(order.size());
        // Mark edges by the index of their initial vertex. A cyclic edge of
        // index n-1 leads back to order[0]. Interval paths omit this edge.
        int edge_count = cycle ? n : n - 1;
        std::vector<bool> fixed(edge_count, true);
        std::vector<Order> choices;
        int stop = cycle ? n - 2 : n - 1;
        for (int i = (cycle ? 0 : 1); i < stop; i += 5) {
            int end = std::min(i + 4, stop);
            if (end - i < 2) continue;
            Order segment(order.begin() + i, order.begin() + end);
            int left = (i + n - 1) % n;
            fixed[left] = false;
            std::fill(fixed.begin() + i, fixed.begin() + end, false);
            std::sort(segment.begin(), segment.end());
            std::set<int> local;
            do {
                int total = edge(order[left], segment.front()) + edge(segment.back(), order[end]);
                for (size_t j = 1; j < segment.size(); ++j) total += edge(segment[j-1], segment[j]);
                local.insert(total % modulus);
            } while (std::next_permutation(segment.begin(), segment.end()));
            choices.emplace_back(local.begin(), local.end());
        }
        int base = 0;
        for (int i = 0; i < edge_count; ++i) {
            if (fixed[i]) base += edge(order[i], order[(i + 1) % n]);
        }
        Order reached{base % modulus};
        for (const Order& options : choices) {
            Order next;
            std::vector<bool> seen(modulus);
            for (int x : reached) {
                for (int y : options) {
                    int z = x + y;
                    if (z >= modulus) z -= modulus;
                    if (!seen[z]) {
                        seen[z] = true;
                        next.push_back(z);
                    }
                }
            }
            reached = std::move(next);
            if (static_cast<int>(reached.size()) == modulus) break;
        }
        return reached;
    }
};

bool prime(int n) {
    for (int d = 2; d * d <= n; ++d) if (n % d == 0) return false;
    return n >= 2;
}

int main() {
    for (int p = 5; p < 283; ++p) {
        if (!prime(p)) continue;
        Ring ring(p);
        Order all(p-1);
        std::iota(all.begin(), all.end(), 1);
        if (p >= 59) {
            int cuts[] = {0, (p - 1) / 3, 2 * (p - 1) / 3, p - 1};
            for (int j = 0; j < 3; ++j) {
                Order interval(all.begin() + cuts[j], all.begin() + cuts[j+1]);
                if (static_cast<int>(ring.costs(interval, false).size()) != ring.modulus)
                    throw std::runtime_error("uncovered interval at p=" + std::to_string(p));
            }
            std::cout << p << " three intervals: all " << p*p << " internal edge sums each\n";
            continue;
        }
        std::map<int,int> tiny_sizes;
        std::map<int,int> seeds_used;
        for (int a = 1; a < p; ++a) for (int b = a+1; b < p; ++b) {
            Order free;
            for (int v : all) if (v != a && v != b) free.push_back(v);
            auto append_terminals = [&]() {
                Order order = free;
                order.push_back(a);
                order.push_back(b);
                return order;
            };
            if (p < 11) {
                std::set<int> seen;
                do {
                    seen.insert(ring.cycle_sum(append_terminals()));
                } while (std::next_permutation(free.begin(), free.end()));
                ++tiny_sizes[static_cast<int>(seen.size())];
                continue;
            }
            std::vector<bool> seen(ring.modulus);
            int count = 0;
            for (int r = 1; r <= p - 3; ++r) {
                for (int z : ring.costs(append_terminals(), true)) if (!seen[z]) {
                    seen[z] = true;
                    ++count;
                }
                if (count == ring.modulus) {
                    ++seeds_used[r];
                    break;
                }
                std::rotate(free.begin(), free.begin()+1, free.end());
            }
            if (count != ring.modulus) throw std::runtime_error("uncovered terminal pair at p=" + std::to_string(p));
        }
        std::cout << p << (p < 11 ? " image sizes: " : " seed counts: ");
        for (auto entry : (p < 11 ? tiny_sizes : seeds_used))
            std::cout << entry.first << " (" << entry.second << " pairs) ";
        std::cout << '\n';
    }
}
