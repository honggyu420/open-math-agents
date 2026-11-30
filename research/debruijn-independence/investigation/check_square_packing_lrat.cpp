// Check a positive-hint text LRAT refutation against a DIMACS file.
// Each new clause must follow by reverse unit propagation from earlier clauses.
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Clause = std::vector<int>;

static void require(bool value, const char* why) {
    if (!value) throw std::runtime_error(why);
}

static int integer(const char*& p) {
    while (*p == ' ' || *p == '\t') ++p;
    char* end = nullptr;
    long n = std::strtol(p, &end, 10);
    require(end != p && n >= -2147483647L && n <= 2147483647L, "invalid integer");
    p = end;
    return static_cast<int>(n);
}

int main(int argc, char** argv) {
    try {
        require(argc == 3, "usage: checker input.cnf proof.lrat");
        std::ifstream cnf(argv[1]), proof(argv[2]);
        require(cnf && proof, "could not open input or proof");
        std::string line;
        std::getline(cnf, line);
        std::istringstream header(line);
        std::string p, format;
        int variables, count;
        require(bool(header >> p >> format >> variables >> count) && p == "p" && format == "cnf"
                && variables > 0 && count > 0, "invalid DIMACS header");
        std::vector<Clause> clauses(1);
        while (std::getline(cnf, line)) {
            if (line.empty() || line.front() == 'c') continue;
            const char* at = line.c_str();
            Clause row;
            for (int lit; (lit = integer(at));) {
                require(std::abs(lit) <= variables, "DIMACS variable out of range");
                row.push_back(lit);
            }
            clauses.push_back(std::move(row));
        }
        require(int(clauses.size()) == count + 1, "DIMACS clause count mismatch");
        std::vector<signed char> values(variables + 1, 0);
        std::vector<int> trail;
        auto assign = [&](int lit) {
            int v = std::abs(lit), sign = lit > 0 ? 1 : -1;
            require(v > 0 && v <= variables, "proof variable out of range");
            if (!values[v]) { values[v] = sign; trail.push_back(v); }
            return values[v] == sign;
        };
        int derived = 0;
        bool empty = false;
        while (std::getline(proof, line)) {
            if (line.empty()) continue;
            const char* at = line.c_str();
            int id = integer(at);
            while (*at == ' ' || *at == '\t') ++at;
            if (*at == 'd') continue; // Retaining proved clauses is sound for positive hints.
            require(id == int(clauses.size()), "nonsequential proof clause id");
            Clause row;
            bool contradiction = false;
            for (int lit; (lit = integer(at));) {
                row.push_back(lit);
                if (!assign(-lit)) contradiction = true;
            }
            for (int hint; (hint = integer(at));) {
                require(hint > 0 && hint < id, "unsupported or missing proof hint");
                if (contradiction) continue;
                int unit = 0;
                for (int lit : clauses[hint]) {
                    int value = values[std::abs(lit)];
                    require(value != (lit > 0 ? 1 : -1), "hinted clause already true");
                    if (value == 0) {
                        require(unit == 0 || unit == lit, "hinted clause is not unit");
                        unit = lit;
                    }
                }
                if (unit == 0) contradiction = true;
                else require(assign(unit), "unit assignment failed");
            }
            require(contradiction, "reverse propagation failed to reach a contradiction");
            for (int v : trail) values[v] = 0;
            trail.clear();
            if (row.empty()) empty = true;
            clauses.push_back(std::move(row));
            ++derived;
        }
        require(empty, "no empty clause proved");
        std::cout << "verified " << derived << " derived clauses including the empty clause\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
