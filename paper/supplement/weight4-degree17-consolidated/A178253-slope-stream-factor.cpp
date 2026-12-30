#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <unordered_set>
#include <vector>
using namespace std;
using I=long long;using U=uint64_t;using W=__uint128_t;using V=array<int,3>;
int J,H; 
struct Term{V e;U c;bool operator<(Term const&o)const{return e<o.e||(e==o.e&&c<o.c);}};
using Group=vector<Term>;
vector<vector<Term>> co;
int gcd3(V a){return gcd(gcd(abs(a[0]),abs(a[1])),abs(a[2]));}
int dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
int mass(V u){return max(0,u[0])+max(0,u[1])+max(0,u[2])+max(0,-u[0]-u[1]-u[2]);}
int firstnz(V u){for(int i=0;i<3;i++)if(u[i])return i;abort();}
int par(U c){return __builtin_parityll(c);}
int par128(W c){return par(U(c))^par(U(c>>64));}
int bitlen(U c){return 64-__builtin_clzll(c);}
struct Shift{int x;U c;};
int blockpar(vector<Shift> const&ts,int i,int j){
 int lo=ts[i].x, MX=0;
 for(int k=i;k<j;k++)MX=max(MX,ts[k].x-lo+bitlen(ts[k].c));
 // At most binom(26,3)=2600 terms for J<=23; 16 spare bits conservatively bound carries.
 if(MX+16<=128){W n=0;for(int k=i;k<j;k++)n+=W(ts[k].c)<<(ts[k].x-lo);return par128(n);}
 vector<U> z((MX+16+63)/64+1,0);
 for(int k=i;k<j;k++){int h=ts[k].x-lo,ix=h/64,b=h%64;W v=W(ts[k].c)<<b;
  while(v){W s=W(z[ix])+U(v);z[ix++]=U(s);v=(v>>64)+(s>>64);}
 }
 int p=0;for(U n:z)p^=par(n);return p;
}
int correction(vector<Shift>&ts,int m){
 sort(ts.begin(),ts.end(),[](Shift a,Shift b){return a.x<b.x;});
 int p=0;
 for(int i=0,j;i<(int)ts.size();i=j){j=i+1;
  while(j<(int)ts.size()&&ts[j].x-ts[j-1].x<=2*m)j++;
  if(j>i+1){p^=blockpar(ts,i,j);for(int k=i;k<j;k++)p^=par(ts[k].c);}
 }
 return p;
}
void prepare(){vector<W> f(J+1,1);for(int i=1;i<=J;i++)f[i]=f[i-1]*i;
 co.resize(J+1);for(int m=0;m<=J;m++)for(int a=0;a<=m;a++)for(int b=0;b<=m-a;b++)for(int c=0;c<=m-a-b;c++)
  {W coef=f[m]/(f[a]*f[b]*f[c]*f[m-a-b-c]);assert(coef<=W(UINT64_MAX));co[m].push_back({{a,b,c},U(coef)});}
 for(int m=1;m<=J;m++){int p=0;for(auto t:co[m])p^=par(t.c);assert(p==0);}
}
struct Normal{V u;int p;vector<uint8_t> row,term;vector<uint32_t> mask;};
map<V,Normal> normals;
void build_normals(int low){
 for(int a=0;a<=J;a++)for(int b=-J;b<=J;b++)for(int c=-J;c<=J;c++){
  V u={a,b,c};if(u==V{0,0,0}||u[firstnz(u)]<0||gcd3(u)!=1)continue;
  int p=mass(u);if(p>J||p*J<low)continue;
  Normal N{u,p,vector<uint8_t>(2*H+1),vector<uint8_t>(2*H+1),vector<uint32_t>(2*H+1)};
  int k=firstnz(u),remaining=2*H+1-(p==1);
  for(int m=max(2,p);m<=J;m++){

   map<V,Group> g;
   for(auto t:co[m]){
    V key;for(int i=0;i<3;i++)key[i]=t.e[i]*u[k]-u[i]*t.e[k];
    g[key].push_back(t);
   }
   vector<vector<Shift>> chains;
   for(auto const&[key,terms]:g)if(terms.size()>1){
    vector<Shift> ch;for(auto t:terms){int a=t.e[k]-terms[0].e[k];assert(a%u[k]==0);ch.push_back({a/u[k],t.c});}
    if(m==J)for(int i=0;i<(int)ch.size();i++)for(int j=i+1;j<(int)ch.size();j++){
     int l=ch[j].x-ch[i].x;assert(l);
     for(U x=ch[i].c;x;x&=x-1)for(U y=ch[j].c;y;y&=y-1){
      int z=__builtin_ctzll(x)-__builtin_ctzll(y);
      if(z%l==0){int t=z/l;if(abs(t)<=H&&(t||p!=1))N.term[t+H]=1;}
     }
    }
    chains.push_back(move(ch));
   }
   for(int t=-H;t<=H;t++)if(t||p!=1){
    int parity=0;for(auto const&ch:chains){vector<Shift> ts;for(auto e:ch)ts.push_back({e.x*t,e.c});parity^=correction(ts,m);}
    if(parity){N.mask[t+H]|=uint32_t(1)<<m;if(!N.row[t+H])N.row[t+H]=m;}
   }
  }
  normals.emplace(u,move(N));
 }
}
struct Level{vector<pair<V,vector<uint8_t>>> tables;vector<Group> large;};
vector<Level> canonical(V w){
 vector<Level> out(J+1);
 for(int m=2;m<=J;m++){
  map<int,Group> groups;for(auto t:co[m])groups[dot(t.e,w)].push_back(t);
  set<Group> patterns;for(auto const&[k,h]:groups)if(h.size()>1){Group r=h;V e0=r[0].e;
   for(auto&t:r)for(int i=0;i<3;i++)t.e[i]-=e0[i];
   auto [it,ok]=patterns.insert(r);if(!ok)patterns.erase(it);
  }
  map<V,vector<uint8_t>> tables;
  for(auto const&g:patterns){V u=g[1].e;int div=gcd3(u);for(int&i:u)i/=div;
   if(u[firstnz(u)]<0)for(int&i:u)i=-i;
   int k=firstnz(u);bool col=true;vector<Shift> chain;
   for(auto t:g){if(t.e[k]%u[k]){col=false;break;}int r=t.e[k]/u[k];for(int i=0;i<3;i++)if(t.e[i]!=r*u[i])col=false;chain.push_back({r,t.c});}
   if(!col){out[m].large.push_back(g);continue;}
   auto&tab=tables[u];if(tab.empty())tab.resize(4*J+1);
   for(int t=-2*J;t<=2*J;t++){vector<Shift> ts;for(auto e:chain)ts.push_back({e.x*t,e.c});tab[t+2*J]^=correction(ts,m);}
  }
  for(auto&[u,tab]:tables)if(any_of(tab.begin(),tab.end(),[](int p){return p;}))out[m].tables.push_back({u,move(tab)});
 }
 return out;
}
int rayQ(vector<Level>const&levels,V x){
 vector<Shift> ts;ts.reserve(128);
 for(int m=2;m<=J;m++){
  int p=0;for(auto const&[u,tab]:levels[m].tables){int z=dot(u,x)+2*J;if(z>=0&&z<(int)tab.size())p^=tab[z];}
  for(auto const&g:levels[m].large){ts.clear();for(auto e:g)ts.push_back({dot(e.e,x),e.c});p^=correction(ts,m);}
  if(p)return m;
 }
 return 0;
}
array<int,3> eg(int a,int b){if(!b)return {abs(a),a<0?-1:1,0};auto g=eg(b,a%b);return {g[0],g[2],g[1]-(a/b)*g[2]};}
int mod(I a,int b){int r=a%b;return r<0?r+b:r;}
vector<Normal const*> orth(int A,int B,int d){
 int g=gcd(B,d),M=d/g,beta=0;
 if(M>1){auto k=eg(B/g,M);assert(k[0]==1);beta=mod(k[1],M);}
 vector<Normal const*> ns;int missing=0;
 for(int i=0;i<=J/g;i++){int x=g*i,r=mod(-i*A*beta,M),lo=i? -J:0;
  for(int y=lo+mod(r-lo,M);y<=J-x;y+=M){if(!x&&!y)continue;
   int num=-(A*x+B*y);assert(num%d==0);V u={x,y,num/d};
   if(gcd3(u)!=1||mass(u)>J)continue;
   auto it=normals.find(u);if(it==normals.end())missing++;else ns.push_back(&it->second);
  }
 }
 assert(!missing||missing+(int)ns.size()<2);return ns;
}
bool collinear(vector<Normal const*>const&ns){
 for(int i=0;i<(int)ns.size();i++)for(int j=i+1;j<(int)ns.size();j++){
  V a=ns[i]->u,b=ns[j]->u;
  array<int,4> aa={-a[0]-a[1]-a[2],a[0],a[1],a[2]},bb={-b[0]-b[1]-b[2],b[0],b[1],b[2]};
  for(int s:{-1,1})for(int t:{-1,1}){
   int T=0;for(int k=0;k<4;k++)T+=max({0,s*aa[k],t*bb[k]});
   if(T<=J)return false;
  }
 }
 return true;
}
void denominator(int d,string out){
 vector<I> hist(d);I rays=0,dirs=0,largest=0,certified=0,maskRays=0;
 for(int B=0;B<=d;B++){int gd=gcd(B,d);
  for(int A=0;A<=B;A++){if(gcd(A,gd)!=1)continue;
   auto ns=orth(A,B,d);if(ns.size()<2)continue;
   dirs++;bool factor=collinear(ns);if(factor)certified++;
   auto g=eg(A,B),h=eg(g[0],d);assert(h[0]==1);int alpha=h[1]*g[1],beta=h[1]*g[2];
   int M=2*H*J+d,base=2*M+1;unordered_set<U> points;
   for(int i=0;i<(int)ns.size();i++)for(int j=i+1;j<(int)ns.size();j++){
    auto a=ns[i],b=ns[j];int D=a->u[0]*b->u[1]-a->u[1]*b->u[0];
    if(!D)continue;if(D<0){swap(a,b);D=-D;}
    int U0=a->u[1]*b->u[2]-a->u[2]*b->u[1],V0=a->u[2]*b->u[0]-a->u[0]*b->u[2];assert(U0*d==D*A&&V0*d==D*B&&D%d==0);
    int G=D/d;
    for(int s=-H;s<=H;s++)if((s||a->p!=1)&&(!factor||a->mask[s+H]))for(int t=-H;t<=H;t++)if(t||b->p!=1){
     if(factor){if(!b->mask[t+H]||!((a->mask[s+H]|b->mask[t+H])&(uint32_t(1)<<J)))continue;}
     else if(!a->term[s+H]&&!b->term[t+H])continue;
     int aa=s*b->u[1]-t*a->u[1],bb=t*a->u[0]-s*b->u[0];I c=-(I(alpha)*aa+I(beta)*bb);
     if(c%G)continue;int r=mod(c/G,d),x=aa+U0*r,y=bb+V0*r;
     if(x%D||y%D)continue;int m=x/D,n=y/D;
     if((!A&&m<=0)||(A==B&&n<=m)||(B==d&&r<=n))continue;
     assert(abs(m)<=M&&abs(n)<=M);points.insert((U(m+M)*base+n+M)*d+r);
    }
   }
   rays+=points.size();largest=max(largest,(I)points.size());
   if(factor)maskRays+=points.size();
   vector<Level> levels;if(!factor)levels=canonical({A,B,d});
   for(U key:points){int r=key%d;key/=d;int b=int(key%base)-M,a=int(key/base)-M;V x={a,b,r};
    int count=0;uint32_t mask=0;
    for(auto n:ns){int t=dot(n->u,x);if(abs(t)<=H){if(factor)mask^=n->mask[t+H];if(n->row[t+H]==J)count--;}}
    if(factor)count+=(mask&&(int)__builtin_ctz(mask)==J);
    else count+=(rayQ(levels,x)==J);
    hist[r]+=count;
   }
  }
 }
 string path=out+"/d"+to_string(d)+".json",tmp=path+".tmp";ofstream f(tmp);
 f<<"{\"hist\":[";
 for(int m=0;m<J;m++)f<<"{},";
 f<<"{";bool first=true;for(int r=0;r<d;r++)if(hist[r]){if(!first)f<<",";first=false;f<<"\""<<d<<","<<r<<"\":"<<hist[r];}
 f<<"}],\"nr\":"<<rays<<",\"nw\":"<<dirs<<",\"maxRays\":"<<largest<<",\"certified\":"<<certified<<",\"maskRays\":"<<maskRays<<"}\n";f.close();filesystem::rename(tmp,path);
 cerr<<"DONE "<<d<<" "<<rays<<" "<<dirs<<"\n";
}
int main(int argc,char**argv){
 if(argc!=5)return 2;
 J=stoi(argv[1]);H=2*J+stoi(argv[2]);assert(2<=J&&J<=23&&H<=47);
 vector<int> ds;istringstream ss(argv[3]);string token;while(getline(ss,token,','))ds.push_back(stoi(token));
 prepare();build_normals(*min_element(ds.begin(),ds.end()));
 for(int d:ds)denominator(d,argv[4]);
}
