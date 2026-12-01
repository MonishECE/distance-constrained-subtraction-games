// Exact finite-window + starting-template bridge certificate for D(k,1).
// Space O(k); no published certificate input. Use C++17.
// If all k rows at t and t+p match and the complete starting bridge
// matches, induction proves the template for all n for this fixed k.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 if(argc<4){cerr<<"usage: certify_window odd_j k t\n";return 2;}
 const int j=atoi(argv[1]),k=atoi(argv[2]),t=atoi(argv[3]);
 if(j<7||j>25||j%2==0||k<1||t<0){cerr<<"bad arguments\n";return 2;}
 const int u=(2+8*(1<<(j-2)))/3;
 const int A=4*u-2, p=2*k+A+2;
 const int bridge=t+k+p-1;
 const int N=max(bridge,p+A);
 vector<uint32_t> minA(k+1,0),maxA(k+1,0);
 vector<uint32_t> refLo(k,0),refHi(k,0);
 int index=0,badStart=-1,badRow=-1,checked=0;
 for(int n=0;n<=N;n++){
  const uint32_t mn=minA[index],mx=maxA[index];
  minA[index]=0;maxA[index]=0;
  int lo=0,hi=0;
  bool losing=(mn==0);
  if(losing){lo=1;hi=k;}
  else {lo=max(1,static_cast<int>(mx)-1);hi=min(k,static_cast<int>(mn)+1);if(lo>hi)lo=hi=0;}
  const int v=n%p;
  const bool predicted=v==0||v==A||v==k+A+1;
  if(badStart<0&&losing!=predicted)badStart=n;
  if(n>=t&&n<t+k){refLo[n-t]=lo;refHi[n-t]=hi;}
  if(n>=t+p&&n<t+p+k){
   int offset=n-(t+p);
   if(badRow<0&&(refLo[offset]!=static_cast<uint32_t>(lo)||refHi[offset]!=static_cast<uint32_t>(hi)))badRow=offset;
   checked++;
  }
  const int last=min(hi,N-n);
  for(int r=lo;r>0&&r<=last;r++){
   int target=index+r;
   if(target>k)target-=k+1;
   if(minA[target]==0||r<static_cast<int>(minA[target]))minA[target]=r;
   if(r>static_cast<int>(maxA[target]))maxA[target]=r;
  }
  if(++index==k+1)index=0;
 }
 bool pass=badRow<0&&badStart<0&&checked==k;
 cout<<"j="<<j<<" k="<<k<<" A="<<A<<" p="<<p<<" t="<<t<<" bridge="<<bridge<<" horizon="<<N<<" compared_rows="<<checked<<" row_first_mismatch="<<badRow<<" start_first_mismatch="<<badStart<<" status="<<(pass?"PROVED_FIXED_K":"NOT_CERTIFIED")<<"\n";
 return pass?0:1;
}
