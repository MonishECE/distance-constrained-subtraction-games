// Exact streaming D(k,1) interval recurrence. Maintains only k+1 event slots.
// Independent of published certificates and previously generated outputs.
// Invariant: each row Q_n sends one event to target n+r for each r in Q_n.
// See README for the proof and memory requirements.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: stream_probe odd_j k\n";return 2;}
 const int j=atoi(argv[1]),k=atoi(argv[2]);
 if(j<7 || j>25 || j%2==0 || k<1){cerr<<"need odd j=7..25, k>0\n";return 2;}
 const int u=(2+8*(1<<(j-2)))/3;
 const int A=4*u-2, h=A/2, C=10*u-6;
 const int p=2*k+A+2, N=p+A, small=p+u, mid=p+h;
 const int W=k+1;
 vector<uint32_t> mn(W,0), mx(W,0);
 vector<int> smallR,midR,nearLo(7,-1),nearHi(7,-1);
 int slot=0,bad=-1,loSmall=-1,hiSmall=-1,loMid=-1,hiMid=-1;
 for(int n=0;n<=N;n++){
  const uint32_t lowA=mn[slot],highA=mx[slot];
  mn[slot]=0;mx[slot]=0;
  int lo=0,hi=0;
  const bool startingLosing=(lowA==0);
  if(startingLosing){lo=1;hi=k;}
  else {lo=max(1,static_cast<int>(highA)-1); hi=min(k,static_cast<int>(lowA)+1);if(lo>hi)lo=hi=0;}
  const int residue=n%p;
  const bool expected=(residue==0||residue==A||residue==k+A+1);
  if(bad<0 && startingLosing!=expected)bad=n;
  if(n>=C && n<=C+6){nearLo[n-C]=lo;nearHi[n-C]=hi;}
  if(n==small){loSmall=lo;hiSmall=hi;}
  if(n==mid){loMid=lo;hiMid=hi;}
  const int last=min(hi,N-n);
  for(int r=lo;r>0 && r<=last;r++){
    const int t=n+r;
    int target=slot+r;
    if(target>=W)target-=W;
    if(mn[target]==0||r<static_cast<int>(mn[target]))mn[target]=r;
    if(r>static_cast<int>(mx[target]))mx[target]=r;
    if(t==small)smallR.push_back(r);
    if(t==mid)midR.push_back(r);
  }
  if(++slot==W)slot=0;
 }
 auto printSet=[](const vector<int>&set){cout<<"{";for(size_t i=0;i<set.size();i++)cout<<(i?",":"")<<set[i];cout<<"}";};
 cout<<"j="<<j<<" k="<<k<<" u="<<u<<" A="<<A<<" C="<<C<<" p="<<p<<" N="<<N<<"\n";
 cout<<"smallA=";printSet(smallR);cout<<" Qsmall=["<<loSmall<<","<<hiSmall<<"]\n";
 cout<<"midA=";printSet(midR);cout<<" Qmid=["<<loMid<<","<<hiMid<<"]\n";
 cout<<"first_template_mismatch="<<bad<<"\n";
 cout<<"near_C=";for(int d=0;d<=6;d++)cout<<(d?",":"")<<d<<":["<<nearLo[d]<<","<<nearHi[d]<<"]";cout<<"\n";
}
