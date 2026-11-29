#pragma once
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iterator>
#include <stdexcept>
#include <vector>

struct FrontierSeed {
    using U = std::uint32_t;
    std::array<std::array<U,256>,4> ranks{};
    std::vector<unsigned char> bytes;
    explicit FrontierSeed(const char* path) {
        U fib[34]={0,1};
        for(int i=2;i<=33;++i)fib[i]=fib[i-1]+fib[i-2];
        std::ifstream f(path,std::ios::binary);
        bytes.assign(std::istreambuf_iterator<char>(f),{});
        if(bytes.size()!=(fib[33]+7)/8)throw std::runtime_error("invalid seed length");
        for(int j=0;j<31;++j)for(U b=0;b<256;++b)
            if(b&(1U<<(j%8)))ranks[j/8][b]+=fib[32-j];
    }
    bool has(U w) const {
        U d=(w>>1)&~w;
        if(!d)return std::popcount(w)%2==0;
        U k=ranks[0][d&255]+ranks[1][(d>>8)&255]+ranks[2][(d>>16)&255]+ranks[3][d>>24];
        return (bytes[k>>3]>>(k&7))&1;
    }
};
