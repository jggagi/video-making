#include <metal_stdlib>
using namespace metal;
struct P { float2 pos; float2 size; float rot, alpha, time, flag, intensity, flip, tint, pad; };
struct V {float4 position [[position]];float2 uv;};
vertex V vert(uint id [[vertex_id]], constant P& p [[buffer(0)]]) {
 float2 uv=float2(id%2,id/2);
 float2 v=(uv-.5)*p.size;
 float c=cos(p.rot),s=sin(p.rot);
 float2 q=p.pos+float2(c*v.x-s*v.y,s*v.x+c*v.y);
 return {float4(q.x/540-1,1-q.y/960,0,1),float2(uv.x,p.flip?1-uv.y:uv.y)};
}
float rnd(float2 p) {
 float3 q=fract(p.xyx*float3(.1031,.1030,.0973));
 q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);
}
float rainfall(float2 q,float t,float scale,float v){
 float2 p=q;p.x+=p.y*.14;p.y-=t*v;
 p/=float2(37,196)*scale;
 float2 i=floor(p),u=fract(p);float h=rnd(i);
 float x=abs(u.x-.15-.70*h),y=abs(u.y-.18-.60*rnd(i.yx+77.));
 return (1-smoothstep(.001,.029,x))*(1-smoothstep(.0,.06+h*.10,y))*(.12+.52*h);
}
fragment half4 mainFrag(V in [[stage_in]],constant P &p [[buffer(0)]],texture2d<half> img [[texture(0)]]){
 constexpr sampler sm(filter::linear,address::clamp_to_edge);
 float2 u=in.uv;
 float t=p.time;
 if(p.flag==1){
   float y=u.y*560.; float a=sin(y*.67+t*2.8+u.x*8.)+sin(y*1.6-t*1.9+u.x*23.);
   u.x+=a*.006+sin(19*u.y+t+u.x*9.)*.006;
   u.y+=a*.004+sin(y*3.-t*3.)*.005;
 }
 if(p.flag==2){
   float2 q=u*float2(1080.,1920.);
   float f=rainfall(q,t,.65,854.)+rainfall(q+646.,t,1.1,1240.)+rainfall(q+254.,t,1.7,1615.);
   f*=p.intensity;
   float grain=(rnd(floor(q*1.65)+floor(t*9.)*1.7)-.5)*.024;
   float vign=dot(u-.5,u-.5)*.27+.028;
   return half4(half3(float3(.68,.88,1.)*f+grain+.009),half(min(.83,vign+f*.66)));
 }
 half4 col=img.sample(sm,u);
 if(p.flag==1)col.rgb*=half3(.73,.90,1.);
 return col*half(p.alpha);
}
