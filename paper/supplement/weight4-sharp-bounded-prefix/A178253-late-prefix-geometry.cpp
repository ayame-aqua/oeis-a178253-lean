#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
#include <algorithm>
using namespace std;using V=array<int,3>;
int gcd3(V u){return gcd(gcd(abs(u[0]),abs(u[1])),abs(u[2]));}
int mass(V u){return max(0,u[0])+max(0,u[1])+max(0,u[2])+max(0,-u[0]-u[1]-u[2]);}
int main(){
 vector<V> norm[37];
 for(int a=0;a<=36;a++)for(int b=-36;b<=36;b++)for(int c=-36;c<=36;c++){
  V u={a,b,c};if((a?a:b?b:c)<=0||gcd3(u)!=1)continue;
  int m=mass(u);if(m<=36)norm[m].push_back(u);
 }
 ifstream f("expanded.txt");V a;int cap;
 map<int,int> rows;
 map<V,pair<V,V>> extreme;vector<array<int,10>> high;
 while(f>>a[0]>>a[1]>>a[2]>>cap){
  int p=mass(a);assert(p<=24&&p*cap>=577&&cap<=36);
  for(int m=25;m<=cap;m++)if(p*m>=577)for(V b:norm[m]){
   int d=a[0]*b[1]-a[1]*b[0],A=a[1]*b[2]-a[2]*b[1],B=a[2]*b[0]-a[0]*b[2];
   if(d<0){d=-d;A=-A;B=-B;}
   if(d<577||A<0||B<A||B>d)continue;
   int g=gcd3({A,B,d});assert(g>0);
   d/=g;A/=g;B/=g;if(d<577)continue;
   auto it=rows.find(d);if(it==rows.end()||m<it->second)rows[d]=m;
   if(d>=761)high.push_back({A,B,d,a[0],a[1],a[2],b[0],b[1],b[2],m});
    if(d>792){V w={A,B,d};assert(m==34);auto [it,ok]=extreme.emplace(w,make_pair(a,b));if(!ok)assert(it->second.first==a&&it->second.second==b);}
  }
 }
 ofstream o("cpp-rows.csv");o<<"d,minimum_second_mass\n";for(auto[d,m]:rows)o<<d<<","<<m<<"\n";
 ofstream e("cpp-extreme.csv");e<<"A,B,d,a0,a1,a2,b0,b1,b2\n";for(auto[w,p]:extreme){for(int n:w)e<<n<<",";for(int n:p.first)e<<n<<",";e<<p.second[0]<<","<<p.second[1]<<","<<p.second[2]<<"\n";}
 sort(high.begin(),high.end());high.erase(unique(high.begin(),high.end()),high.end());ofstream hf("cpp-high.csv");hf<<"A,B,d,a0,a1,a2,b0,b1,b2,m\n";for(auto row:high){for(int k=0;k<10;k++)hf<<row[k]<<(k==9?"\n":",");}
 cout<<"high pairs "<<high.size()<<"\n";
 cout<<"denominators "<<rows.size()<<" extreme slopes "<<extreme.size()<<"\n";
}
