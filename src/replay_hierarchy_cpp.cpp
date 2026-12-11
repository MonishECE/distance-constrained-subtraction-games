// Independent C++17 check of exact fixed-parameter D(k,1) certificates.
// The code DOES NOT read the published certificate CSV.
// It uses exact row values. A hash only finds possible equal windows;
// each matching window is checked again by direct equality.
// Build: g++ -std=c++17 -O3 -Wall -Wextra -pedantic -o replay_cpp src/replay_hierarchy_cpp.cpp
// Run: ./replay_cpp --max-cases 100 --output artifacts/hierarchy_cpp.jsonl
// See docs/REPLAY_CPP.md before using this tool as research evidence.

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using I64 = int64_t;
using U64 = uint64_t;

struct Regime {int j, kind, A, lo, hi;};
const std::vector<Regime> REGIMES = {
    {3,0,14,11,11}, {3,1,22,17,17},
    {5,0,54,42,53}, {5,1,86,58,78},
    {7,0,214,170,213}, {7,1,342,234,313},
    {9,0,854,682,853}, {9,1,1366,938,1251},
    {11,0,3414,2730,3413}, {11,1,5462,3754,5007},
    {13,0,13654,10922,13653}, {13,1,21846,15018,20025}
};
const std::vector<Regime> COLLAPSES = {
    {0,2,6,5,5}, {0,2,8,7,7}, {3,2,30,29,29}, {5,2,118,117,117},
    {7,2,470,469,469}, {9,2,1878,1877,1877},
    {11,2,7510,7509,7509}, {13,2,30038,30037,30037}
};

struct Cert {int j, kind, k, A, p, t, bridge;};

Cert certify(int j, int kind, int k, int A) {
    const int m = 1;
    const int p = 2*k + A + 2;
    const int upto = 3*p + k + 3;
    std::vector<int> seen(upto+1), min_r(upto+1), max_r(upto+1);
    std::vector<I64> codes(upto+1);
    std::vector<uint8_t> starts(upto+1);
    for(int n=0; n<=upto; ++n) {
        int lo,hi;
        if(seen[n] == 0) {
            codes[n] = -1;
            starts[n] = 1;
            lo=1; hi=k;
        } else {
            lo=std::max(1,max_r[n]-m);
            hi=std::min(k,min_r[n]+m);
            if(lo > hi) { codes[n]=0; continue; }
            codes[n] = (lo==1 && hi==k) ? -1 : 1LL + 1LL*(lo-1)*k + hi;
        }
        int end=std::min(hi,upto-n);
        for(int r=lo; r<=end; ++r) {
            int target=n+r;
            if(seen[target] == 0) min_r[target]=max_r[target]=r;
            else {
                if(min_r[target]>r) min_r[target]=r;
                if(max_r[target]<r) max_r[target]=r;
            }
            ++seen[target];
        }
    }
    const U64 BASE=11400714819323198485ULL;
    U64 high=1;
    for(int i=1;i<k;++i) high *= BASE;
    std::vector<U64> hashes(3*p+1);
    U64 value=0;
    for(int i=0;i<k;++i) value=value*BASE+U64(codes[i]+2);
    hashes[0]=value;
    for(int i=1;i<=3*p;++i) {
        value=(value-U64(codes[i-1]+2)*high)*BASE + U64(codes[i+k-1]+2);
        hashes[i]=value;
    }
    int witness=-1;
    for(int t=0;t<=2*p;++t) {
        if(hashes[t] != hashes[t+p]) continue;
        bool exact=true;
        for(int i=0;i<k;++i) {
            if(codes[t+i]!=codes[t+p+i]) { exact=false; break; }
        }
        if(exact) { witness=t; break; }
    }
    if(witness<0) throw std::runtime_error("no exact repeated k-row window");
    int bridge = witness+k+p-1;
    if(bridge > upto) throw std::runtime_error("bridge beyond horizon");
    for(int n=0;n<=bridge;++n) {
        int res=n%p;
        bool expect=(res==0 || res==A || res==k+A+1);
        if(bool(starts[n])!=expect) {
            throw std::runtime_error("wrong starting residue at n="+std::to_string(n));
        }
    }
    return {j,kind,k,A,p,witness,bridge};
}

int main(int argc, char**argv) {
    int from_index=0,max_cases=0;
    bool replace=false;
    std::string output="artifacts/hierarchy_cpp.jsonl";
    for(int i=1;i<argc;++i) {
        std::string name=argv[i];
        if(name=="--from-index" && i+1<argc) from_index=std::stoi(argv[++i]);
        else if(name=="--max-cases" && i+1<argc) max_cases=std::stoi(argv[++i]);
        else if(name=="--output" && i+1<argc) output=argv[++i];
        else if(name=="--replace") replace=true;
        else {std::cerr<<"Unknown/invalid argument: "<<name<<"\n";return 2;}
    }
    if(from_index<0 || max_cases<0) return 2;
    if(replace && from_index != 0) {
        std::cerr << "--replace needs --from-index 0\n"; return 2;
    }
    // Reject accidental duplicates or gaps in a saved certificate record.
    if(!replace) {
        std::ifstream old(output);
        if(old) {
            int saved=0;
            std::string line;
            while(std::getline(old,line)) if(!line.empty()) ++saved;
            if(saved != from_index) {
                std::cerr << "Checkpoint length " << saved
                          << " differs from --from-index " << from_index << "\n";
                return 2;
            }
        } else if(from_index != 0) {
            std::cerr << "Missing checkpoint for nonzero --from-index\n"; return 2;
        }
    }
    std::ofstream out(output, replace ? std::ios::trunc : std::ios::app);
    if(!out) {std::cerr<<"Cannot open "<<output<<"\n";return 2;}
    std::vector<Cert> tasks;
    for(const Regime& rg: REGIMES)
        for(int k=rg.lo;k<=rg.hi;++k) tasks.push_back({rg.j,rg.kind,k,rg.A,0,0,0});
    for(const Regime& rg: COLLAPSES)
        tasks.push_back({rg.j,rg.kind,rg.lo,rg.A,0,0,0});
    int count=0,index=0;
    for(const Cert& task: tasks) {
        if(index<from_index) {++index; continue;}
        if(max_cases && count>=max_cases) break;
        Cert cert;
        try {cert=certify(task.j,task.kind,task.k,task.A);}
        catch(const std::exception& e) {
            std::cerr<<"FAIL index="<<index<<" j="<<task.j<<" k="<<task.k
                     <<" A="<<task.A<<" reason="<<e.what()<<"\n";
            return 1;
        }
        out<<"{\"status\":\"PASS\",\"index\":"<<index
           <<",\"j\":"<<cert.j<<",\"kind\":"<<cert.kind
           <<",\"k\":"<<cert.k<<",\"A\":"<<cert.A
           <<",\"p\":"<<cert.p<<",\"t\":"<<cert.t
           <<",\"bridge\":"<<cert.bridge<<"}\n";
        out.flush();
        ++index;
        ++count;
        if(count%100==0) std::cerr<<"PASS new="<<count<<" last_index="<<(index-1)<<"\n";
    }
    std::cout<<"PASS newly="<<count<<" starting_index="<<from_index
             <<" next_index="<<index<<" total_tasks="<<tasks.size()<<"\n";
}
