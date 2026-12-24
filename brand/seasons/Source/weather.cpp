// Maplepreneur. Periodic atmospheric animation over an opaque 4K painting.
// Coordinates use a 1672 x 941 reference layout. Only discrete sprites are drawn.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <string>
#include <vector>
#include <random>
#include <png.h>
using namespace std;
constexpr int W=3840,H=2160;
constexpr double tau=6.283185307179586;
struct RGB{unsigned char r,g,b;};
static_assert(sizeof(RGB)==3);
vector<RGB> paint(W*H),canvas(W*H);
double unit(double d){return d-floor(d);}
int px(double x){return int(round(2.29665*x));}
inline void light(int x,int y,int w,int h,int c,double a){
 if(a<=0||x>=W||y>=H||x+w<=0||y+h<=0)return;
 int z=clamp((int)(a*256+.5),0,256);
 int r=z*(c>>16),g=z*((c>>8)&255),b=z*(c&255);int u=256-z;
 for(int j=max(y,0);j<min(y+h,H);j++){
   RGB *q=&canvas[j*W+max(x,0)];
   for(int i=max(x,0);i<min(x+w,W);i++,q++){
    q->r=(u*q->r+r)>>8;q->g=(u*q->g+g)>>8;q->b=(u*q->b+b)>>8;
   }
 }
}
void box(double x,double y,double w,double h,int color,double a){
 light(px(x-w*.5),px(y-h*.5),max(1,px(w)),max(1,px(h)),color,a);
}
void spark(double x,double y,double m,int c,double a){
 box(x,y,2*m,2*m,c,a);box(x,y,m*5,m,c,a*.7);box(x,y,m,m*6,c,a*.7);
}
void halo(double x,double y,double m,int c,double a){
 for(int i=4;i>0;--i){box(x,y,m*i,m*i*.72,c,.07*a);box(x,y,m*i*.72,m*i,c,.07*a);}
}
int main(int argc,char**argv){
 if(argc<3)return 1;
 string k=argv[1];bool xmas=k=="Christmas",winter=k=="Winter",spring=k=="Spring",summer=k=="Summer",fall=k=="Autumn";
 int frames=288;
 png_image f{};f.version=PNG_IMAGE_VERSION;
 if(!png_image_begin_read_from_file(&f,argv[2])||f.width!=W||f.height!=H)return 2;
 f.format=PNG_FORMAT_RGB;
 if(!png_image_finish_read(&f,nullptr,paint.data(),0,nullptr))return 3;
 mt19937 gen(1967);double v[1800][7];
 for(auto &l:v)for(double &a:l)a=double(gen())/gen.max();
 int start=argc>3?atoi(argv[3]):0,stop=argc>4?atoi(argv[4]):frames;
 for(int fr=start;fr<stop;fr++){
   canvas=paint;
   double t=(fr%frames)/double(frames),p=t*tau;
   // Near and distant ripples, each highlight breathes and travels at its own phase.
   for(int j=0;j<530;j++){
     auto s=v[j];double x=23+s[0]*1640,y=655+275*s[1];
     double limit=x<645?656:(x<920?801:x<1100?795:x<1220?802:x<1340?829:864);
     if(y<limit || (x<415 && y>(753+x*.44)))continue;
     double u=unit(t*(2+int(s[2]*3))+s[3]),q=sin(tau*.5*u),scale=(y-600)/380;
     double width=(4+scale*27*s[4])*q;
     x+=(u-.5)*(11+31*scale)*(s[5]>.4?1:-1);y+=sin(tau*u)*1.1;
     double a=.11+.24*s[6];
     bool warm=fabs(x-582)<30+scale*120 || (x>1040 && x<1180) || (x>1340 && xmas);
     int col=warm?0xffdf94:spring?0xffd4ed:fall?0xfc9867:0x96e9ff;
     if(s[5]<.38)col=0x342451;
     box(x,y,width,scale*1.7+.52,col,a*q*q);
     if(warm&&s[6]>.72)box(x+4,y+2.4,width*.46,1.2,0xfff5be,.39*q*q);
   }
   if(!summer){
    // Puffs rise from the chimney, stretch into the breeze and dissipate.
    for(int i=0;i<34;++i){
      double u=unit(i/34.+2*t),swirl=sin(tau*(u*1.3-t*.0)+p);
      double y=350-176*u+u*4*cos(p*2+u*15);
      double x=1192+84*pow(u,1.4)+u*14*swirl+sin(p*3-12*u)*5;
      double a=(.15+.16*cos(u*2.3))*(1-u)*min(1.,20*u)*(spring?.53:1.);
      for(int j=0;j<5;j++){
       auto s=v[600+i*5+j];double scale=(5+26*u);
       double xl=x+(s[2]-.5)*1.7*scale, yl=y+(s[0]-.5)*scale;
       double m=round(1.6+u*3)*2;
       box(round(xl/2)*2,round(yl/2)*2,m*(1+s[4]),m*(1.2+s[1]),j%2?0xffdfc2:0xd4c5e0,a*(.23+s[6]));
      }
    }
   }
   // Christmas bulbs pulse gently in sequence. The house does not move.
   if(xmas){
    double lamp[][2]={{1469,276},{1430,373},{1485,350},{1452,433},{1518,453},{1424,467},{1400,493},{1498,481},{1535,540},{1443,596},{1398,568},{1348,611},{1524,592},{1470,513},{1564,553},{1548,635},{1079,410},{1048,458},{1011,520},{973,575},{1117,467},{1152,520},{1195,575},{1242,589},{1280,589},{1326,589}};
    int ii=0;for(auto &pt:lamp){
     double m=.5+.5*cos(p*(ii?3:2)-ii*1.18);double z=m*m*m*m;
     halo(pt[0],pt[1],ii?7:17,0xffba4b,z);
     spark(pt[0],pt[1],ii?1.9:5.3,0xfffbc2,z*.89);ii++;
    }
   }
   if(xmas||winter||fall){
    for(int j=780;j<820;j++){
     auto s=v[j];double x=s[0]*960,y=s[1]*182;
     spark(x,y,1+s[4],0xfff1d9,pow(.5+.5*cos(p*(2+int(2*s[2]))+s[3]*tau),8)*.8);
    }
   }
   if(winter){
     // Soft travelling emission only on the green curtains, leaving stars and mountains sharp.
     for(int y=0;y<px(344);y+=4)for(int x=0;x<px(1360);x+=4){
       RGB c=paint[y*W+x];
       if(c.g<=c.r+64||c.g<96||c.b<c.r+40)continue;
       double z=sin(x*.005-y*.001+p+sin(p*2+x*.002));
       light(x,y,4,4,z>0?0xadffd1:0x39459b,abs(z)*.12*min(1.,(c.g-c.r-64)*.011));
     }
   }
   for(int j=820;j<(xmas?1310:winter?1030:896);j++){
    auto s=v[j];double u=unit(t+s[0]);double z=s[2];double trem=tau*s[4];
    if(summer){
     double x=(s[1]<.51?70+s[1]*1060:850+(s[1]-.51)*1610)+cos(p+trem)*26;
     double y=519+s[5]*256+sin(p*2+trem)*10+sin(p+trem*2)*9;
     double a=pow(.5+.5*sin(p*(2+int(s[3]*3))+trem),4);
     halo(x,y,3+3*z,0xf6ee61,a);box(x,y,2+z*2,2+z*2,0xfffb92,a);
    }else if(xmas||winter){
     double x=1790*s[1]-95+82*u+sin(u*tau*(1+int(3*s[5]))+trem)*(8+z*18);
     double y=-130+u*(1111+z*375);
     double m=1.1+z*z*3.2,a=(.32+.55*z)*(.85+.15*cos(trem+p*4));
     box(x,y,m,m,0xfff9f3,a);if(z>.95)box(x,y,m*1.75,1.7,0xfff9f3,a*.62);
    }else{
     double x=1020+s[1]*854-u*(150+460*z)+34*sin(trem+u*16);
     double y=s[5]*210-88+u*(765+z*260)+10*cos(trem+u*15);
     double a=min(1.,u*8)*min(1.,(1-u)*9)*(.56+.44*z);
     double roll=sin(u*21+trem);
     double m=(1.45+z*1.8)*(spring?.84:1.1);
     int tone=spring?(z<.5?0xffbfdc:0xffe3e5):(s[4]<.5?0xffb648:0xff4b39);
     box(x,y,m*(.8+abs(roll)),m*1.36,tone,a);
     box(x+m*roll,y-m,m*1.1,m,spring?0xfff7d9:0xff9163,a);
     if(fall)box(x-m*roll,y+m,m*.8,m*.65,0xcd4646,a);
    }
   }
   if(fwrite(canvas.data(),sizeof(RGB),canvas.size(),stdout)!=canvas.size())return 4;
 }
}
