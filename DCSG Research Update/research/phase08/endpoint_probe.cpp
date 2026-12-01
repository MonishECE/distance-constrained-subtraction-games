// Independent event-driven recurrence for D(k,1).
// Does not read published certificates. C++17.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
struct Result {
 int j, k,A,u,h,p,N;
 vector<int> small, mid;
 bool small_empty, mid_empty, N_losing;
 int first_mismatch;
 int loSmall,hiSmall,loMid,hiMid;
 vector<int> selected_r, child_n, child_lo, child_hi;
 int C; vector<int> nearC_lo, nearC_hi;
};
Result probe(int j, int k) {
 const int u=(2+8*(1<<(j-2)))/3;
 const int A=4*u-2, h=A/2;
 const int p=2*k+A+2, N=p+A;
 const int s=p+u, z=p+h;
 const int upto=N;
 vector<int> low(upto+1),high(upto+1);
 vector<int> minA(upto+1),maxA(upto+1);
 int first_bad=-1;
 const int residues[3]={0,A,k+A+1};
 for(int n=0;n<=upto;n++){
  int L=0,H=0;
  bool losing=minA[n]==0;
  if(losing){L=1; H=k;}
  else {L=max(1,maxA[n]-1);H=min(k,minA[n]+1);if(L>H){L=H=0;}}
  low[n]=L;high[n]=H;
  const int t=n%p;
  bool predicted=t==residues[0]||t==residues[1]||t==residues[2];
  if(first_bad<0&&losing!=predicted)first_bad=n;
  for(int r=L;r<=H && r>0 && n+r<=upto;r++){
   int nn=n+r;
   if(minA[nn]==0 ||r<minA[nn])minA[nn]=r;
   if(r>maxA[nn])maxA[nn]=r;
  }
 }
 auto getA=[&](int n){vector<int> out;for(int r=1;r<=k && r<=n;r++)if(low[n-r]<=r && r<=high[n-r])out.push_back(r);return out;};
 Result v={j,k,A,u,h,p,N,getA(s),getA(z),low[s]==0,low[z]==0,minA[N]==0,first_bad,low[s],high[s],low[z],high[z],{},{},{},{},0,{},{}};
 v.C=10*u-6;
 for(int d=0;d<=6;d++){
   v.nearC_lo.push_back(low[v.C+d]);
   v.nearC_hi.push_back(high[v.C+d]);
 }
 for(int r:v.small){
   v.selected_r.push_back(r);
   v.child_n.push_back(s-r);
   v.child_lo.push_back(low[s-r]);
   v.child_hi.push_back(high[s-r]);
 }
 return v;
}
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage: endpoint_probe odd_j k\n";return 2;}
 int j=atoi(argv[1]),k=atoi(argv[2]);if(j<7||j>21||j%2==0){cerr<<"j odd in [7,21]\n";return 2;}
 auto v=probe(j,k);
 auto fmt=[](const vector<int>&xs){cout<<"{";for(size_t i=0;i<xs.size();i++)cout<<(i?",":"")<<xs[i];cout<<"}";};
 cout<<"j="<<j<<" k="<<k<<" u="<<v.u<<" A="<<v.A<<" p="<<v.p<<" N="<<v.N<<"\n";
 cout<<"smallA=";fmt(v.small);cout<<" Q_small=["<<v.loSmall<<","<<v.hiSmall<<"]\n";
 cout<<"midA=";fmt(v.mid);cout<<" Q_mid=["<<v.loMid<<","<<v.hiMid<<"]\n";
 for(size_t i=0;i<v.selected_r.size();i++)
   cout<<"child_for_r="<<v.selected_r[i]<<" n="<<v.child_n[i]<<" Q=["<<v.child_lo[i]<<","<<v.child_hi[i]<<"]\n";
 cout<<"C="<<v.C<<" near_C=";
 for(size_t d=0;d<v.nearC_lo.size();d++)cout<<(d?",":"")<<d<<":["<<v.nearC_lo[d]<<","<<v.nearC_hi[d]<<"]";
 cout<<"\n";
 cout<<"N_losing="<<v.N_losing<<" first_template_mismatch="<<v.first_mismatch<<"\n";
}
