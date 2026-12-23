// gcc -O3 -march=native -ffast-math -shared -fPIC globo.c -o /tmp/globo.so -lm
#include <math.h>
#include <stdint.h>
static float PY[4097]; static int ok=0;
static float pat(float p){float q=p*p; return p*(1.0148f+q*q*(0.23185f+q*(-0.14499f+q*0.02406f)));}
void globo(uint8_t*o,int W,int H,const uint8_t*s,int sw,int sh,float cx,float cy,float R,float lon0,float lat0,float luz){
  if(!ok){for(int i=0;i<=4096;i++){float p=asinf(-1.f+2.f*i/4096.f);PY[i]=(1.790857f-pat(p))/(2*1.790857f)*(sh-1);}ok=1;}
  float sl=sinf(lat0),cl=cosf(lat0);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float X=(x-cx)/R,Y=(cy-y)/R,r2=X*X+Y*Y; uint8_t*d=o+3*(y*W+x);
    if(r2>=1.f){float r=sqrtf(r2); if(r<1.16f){float a=(1.16f-r)/.16f;a=a*a*a*.75f*luz;d[0]+=(uint8_t)((90-d[0])*a*(d[0]<90));d[1]+=(uint8_t)((150-d[1])*a*(d[1]<150));d[2]+=(uint8_t)((235-d[2])*a*(d[2]<235));}continue;}
    float Z=sqrtf(1.f-r2),yy=Y*cl+Z*sl,zz=Z*cl-Y*sl; if(yy>1)yy=1; if(yy<-1)yy=-1;
    float lon=atan2f(X,zz)+lon0; float u=lon/6.2831853f+.5f; u-=floorf(u); u*=sw;
    float t=(yy+1.f)*2048.f; int ti=(int)t; if(ti>4095)ti=4095; float v=PY[ti]+(PY[ti+1]-PY[ti])*(t-ti);
    int u0=(int)u%sw,u1=(u0+1)%sw,v0=(int)v,v1=v0+1<sh?v0+1:v0; float fu=u-(int)u,fv=v-v0;
    float sombra=(.42f+.58f*powf(Z,.55f))*(.86f+.14f*(-X*.5f+Y*.6f+.5f))*luz, borda=powf(1.f-Z,3.2f)*.55f*luz;
    float aa=(1.f-sqrtf(r2))*R; if(aa>1)aa=1;
    for(int c=0;c<3;c++){float a=s[3*(v0*sw+u0)+c]*(1-fu)+s[3*(v0*sw+u1)+c]*fu,b=s[3*(v1*sw+u0)+c]*(1-fu)+s[3*(v1*sw+u1)+c]*fu;
      float w=(a*(1-fv)+b*fv)*sombra*.92f; float at=c==0?110:c==1?170:245; w=w*(1-borda)+at*borda; w=d[c]*(1-aa)+w*aa; d[c]=(uint8_t)(w>255?255:w);}
  }}
