#import <Foundation/Foundation.h>
#import <CoreText/CoreText.h>
#import <CoreGraphics/CoreGraphics.h>
#import <CoreVideo/CoreVideo.h>
#import <CoreMedia/CoreMedia.h>
#import <AVFoundation/AVFoundation.h>
#import <Metal/Metal.h>
#import <ImageIO/ImageIO.h>
#include <cmath>
#include <cstdlib>
#include <algorithm>
#include <functional>
#include <map>
#include <string>
#include <vector>
#include <random>
#include <chrono>
using namespace std;
using Tex=id<MTLTexture>;
using F=std::function<void()>;
constexpr double PI=M_PI;
static int W=2160,H=3840; static double T;
static id<MTLDevice> gpu; static id<MTLCommandQueue> queue; static id<MTLRenderPipelineState> pipeline;
static id<MTLRenderCommandEncoder> enc;
static CVMetalTextureCacheRef tc;
static CGContextRef g; static CGColorSpaceRef cs;
static map<string,Tex> cache;
static map<string,CGPoint> dims;
static NSArray *captions,*beats;
static double clamp01(double t){return min(1.,max(0.,t));}
static double ease(double p){p=clamp01(p);return p*p*(3-2*p);}
static double at(double start,double end){return ease((T-start)/(end-start));}
static double lerp(double a,double b,double p){return a+(b-a)*p;}
static double fract(double x){return x-floor(x);}
static double rn(int i){return fract(sin(i*157.317+35.137)*43758.54531);}
void save(){CGContextSaveGState(g);}void restore(){CGContextRestoreGState(g);}
void move(double x,double y){CGContextTranslateCTM(g,x,y);}
void sc(double s){CGContextScaleCTM(g,s,s);}
void rgb(int c,double a=1){CGContextSetRGBFillColor(g,((c>>16)&255)/255.,((c>>8)&255)/255.,(c&255)/255.,a);}
void ink(int c,double w,double a=1){CGContextSetRGBStrokeColor(g,((c>>16)&255)/255.,((c>>8)&255)/255.,(c&255)/255.,a);CGContextSetLineWidth(g,w);CGContextSetLineCap(g,kCGLineCapRound);CGContextSetLineJoin(g,kCGLineJoinRound);}
void rect(double x,double y,double w,double h,int c,double a=1){rgb(c,a);CGContextFillRect(g,CGRectMake(x,y,w,h));}
void box(double x,double y,double w,double h,double r,int c,double a=1){auto path=CGPathCreateWithRoundedRect(CGRectMake(x,y,w,h),r,r,NULL);CGContextAddPath(g,path);rgb(c,a);CGContextFillPath(g);CGPathRelease(path);}
void oval(double x,double y,double rx,double ry,int c,double a=1){rgb(c,a);CGContextFillEllipseInRect(g,CGRectMake(x-rx,y-ry,rx*2,ry*2));}
void ring(double x,double y,double rx,double ry,int c,double w=2,double a=1){ink(c,w,a);CGContextStrokeEllipseInRect(g,CGRectMake(x-rx,y-ry,rx*2,ry*2));}
void line(double x,double y,double xx,double yy,int c,double w=2,double a=1){ink(c,w,a);CGContextMoveToPoint(g,x,y);CGContextAddLineToPoint(g,xx,yy);CGContextStrokePath(g);}
void path(const char* p,int c,double a=1,double w=0){
 CGContextBeginPath(g);
 auto val=[&](){char *e;double x=strtod(p,&e);if(e==p)abort();p=e;return x;};
 while(*p){char cmd=*p++;if(cmd==' '||cmd=='\n')continue;if(cmd=='Z'){CGContextClosePath(g);continue;}
 double x=val(),y=val();
 if(cmd=='M')CGContextMoveToPoint(g,x,y);
 else if(cmd=='L')CGContextAddLineToPoint(g,x,y);
 else if(cmd=='Q'){double a=val(),b=val();CGContextAddQuadCurveToPoint(g,x,y,a,b);}
 else if(cmd=='C'){double a=val(),b=val(),d=val(),e=val();CGContextAddCurveToPoint(g,x,y,a,b,d,e);}
 else abort();}
 if(w){ink(c,w,a);CGContextStrokePath(g);}else{rgb(c,a);CGContextFillPath(g);}
}
void gradient(double x1,double y1,double x2,double y2,int c1,int c2,double a1=1,double a2=1,double radius=0){
 CGFloat colors[]={((c1>>16)&255)/255.,((c1>>8)&255)/255.,(c1&255)/255.,a1,((c2>>16)&255)/255.,((c2>>8)&255)/255.,(c2&255)/255.,a2};
 auto grad=CGGradientCreateWithColorComponents(cs,colors,nullptr,2);
 if(radius)CGContextDrawRadialGradient(g,grad,CGPointMake(x1,y1),0,CGPointMake(x1,y1),radius,0);
 else CGContextDrawLinearGradient(g,grad,CGPointMake(x1,y1),CGPointMake(x2,y2),3);
 CGGradientRelease(grad);
}
void glow(double x,double y,double r,int c,double a){gradient(x,y,0,0,c,c,a,0,r);}
void text(NSString *s,double x,double baseline,double size,int color,NSString* font=@"PingFangSC-Semibold",double spacing=1,int align=0,double alpha=1){
 save();move(x,baseline);CGContextScaleCTM(g,1,-1);CGContextSetTextMatrix(g,CGAffineTransformIdentity);
 rgb(color,alpha);auto f=CTFontCreateWithName((__bridge CFStringRef)font,size,NULL);
 NSDictionary *attrs=@{(__bridge NSString*)kCTFontAttributeName:(__bridge id)f,(__bridge NSString*)kCTForegroundColorFromContextAttributeName:@YES,(__bridge NSString*)kCTKernAttributeName:@(spacing)};
 NSAttributedString* as=[[NSAttributedString alloc] initWithString:s attributes:attrs];
 auto l=CTLineCreateWithAttributedString((__bridge CFAttributedStringRef)as);
 double width=CTLineGetTypographicBounds(l,NULL,NULL,NULL);
 CGContextSetTextPosition(g,align<0?0:(align>0?-width:-width/2),0);CTLineDraw(l,g); CFRelease(l); CFRelease(f); restore();
}
Tex make(int w,int h,F draw){
 size_t ww=w*2,hh=h*2;
 auto bitmap=CGBitmapContextCreate(NULL,ww,hh,8,ww*4,cs,kCGImageAlphaPremultipliedFirst|kCGBitmapByteOrder32Little);
 g=bitmap;CGContextTranslateCTM(g,0,hh);CGContextScaleCTM(g,2,-2);draw();
 MTLTextureDescriptor *d=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:MTLPixelFormatBGRA8Unorm width:ww height:hh mipmapped:NO];
 d.storageMode=MTLStorageModeShared;
 Tex tx=[gpu newTextureWithDescriptor:d];[tx replaceRegion:MTLRegionMake2D(0,0,ww,hh) mipmapLevel:0 withBytes:CGBitmapContextGetData(bitmap) bytesPerRow:ww*4];
 CGContextRelease(bitmap);g=nullptr;return tx;
}
void art(string key,int w,int h,F fn){if(!cache.count(key)){cache[key]=make(w,h,fn);dims[key]=CGPointMake(w,h);}}
struct Params{float x,y,w,h,rot,alpha,t,flag,intensity,flip,tint,pad;};
void show(string n,double x=540,double y=960,double scale=1,double angle=0,double alpha=1,double sy=0,int flag=0,double strength=0){
 if(alpha<=0.0001)return;
 auto z=dims.at(n);Params p{float(x),float(y),float(z.x*scale),float(z.y*(sy?sy:abs(scale))),float(angle),float(alpha),float(T),float(flag),float(strength),float(flag==1),0,0};
 [enc setVertexBytes:&p length:sizeof(p) atIndex:0];[enc setFragmentBytes:&p length:sizeof(p) atIndex:0];[enc setFragmentTexture:cache.at(n) atIndex:0];[enc drawPrimitives:MTLPrimitiveTypeTriangleStrip vertexStart:0 vertexCount:4];
}
#include "artwork.h"
#include "scenes.h"
void setup(){
 gpu=MTLCreateSystemDefaultDevice(); if(!gpu)abort(); queue=[gpu newCommandQueue];cs=CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
 NSError *e=nil;auto source=[NSString stringWithContentsOfFile:@"rain.metal" encoding:NSUTF8StringEncoding error:&e];
 id<MTLLibrary> lib=[gpu newLibraryWithSource:source options:nil error:&e];if(!lib){NSLog(@"%@",e);exit(2);}
 auto d=[MTLRenderPipelineDescriptor new];d.vertexFunction=[lib newFunctionWithName:@"vert"];d.fragmentFunction=[lib newFunctionWithName:@"mainFrag"];
 auto a=d.colorAttachments[0];a.pixelFormat=MTLPixelFormatBGRA8Unorm;a.blendingEnabled=YES;a.sourceRGBBlendFactor=MTLBlendFactorOne;a.destinationRGBBlendFactor=MTLBlendFactorOneMinusSourceAlpha;a.sourceAlphaBlendFactor=MTLBlendFactorOne;a.destinationAlphaBlendFactor=MTLBlendFactorOneMinusSourceAlpha;
 pipeline=[gpu newRenderPipelineStateWithDescriptor:d error:&e];if(!pipeline){NSLog(@"%@",e);exit(2);}
 CVMetalTextureCacheCreate(NULL,NULL,gpu,NULL,&tc);
 NSDictionary *plan=[NSJSONSerialization JSONObjectWithData:[NSData dataWithContentsOfFile:@"timeline.json"] options:0 error:&e];
 captions=plan[@"captions"];beats=plan[@"beats"];if(!beats)abort();
}
void frame(CVPixelBufferRef b,int f,bool cover){
 T=double(f)/60.;
 CVMetalTextureRef ref=NULL;CVReturn r=CVMetalTextureCacheCreateTextureFromImage(NULL,tc,b,NULL,MTLPixelFormatBGRA8Unorm,W,H,0,&ref); if(r||!ref)abort();
 auto tex=CVMetalTextureGetTexture(ref);id<MTLCommandBuffer> cb=[queue commandBuffer];
 auto pass=[MTLRenderPassDescriptor renderPassDescriptor];auto a=pass.colorAttachments[0];a.texture=tex;a.loadAction=MTLLoadActionClear;a.storeAction=MTLStoreActionStore;a.clearColor=MTLClearColorMake(.03,.07,.12,1);
 enc=[cb renderCommandEncoderWithDescriptor:pass];[enc setRenderPipelineState:pipeline];
 drawScene(f,cover);
 [enc endEncoding];enc=nil;[cb commit];[cb waitUntilCompleted];if(cb.error){NSLog(@"%@",cb.error);exit(2);}CFRelease(ref);
}
void still(CVPixelBufferRef b,NSString *name){
 CVPixelBufferLockBaseAddress(b,kCVPixelBufferLock_ReadOnly);
 auto ctx=CGBitmapContextCreate(CVPixelBufferGetBaseAddress(b),W,H,8,CVPixelBufferGetBytesPerRow(b),cs,kCGImageAlphaPremultipliedFirst|kCGBitmapByteOrder32Little);
 auto im=CGBitmapContextCreateImage(ctx);NSURL *url=[NSURL fileURLWithPath:name];auto dest=CGImageDestinationCreateWithURL((__bridge CFURLRef)url,CFSTR("public.png"),1,NULL);CGImageDestinationAddImage(dest,im,NULL);if(!CGImageDestinationFinalize(dest))abort();
 CFRelease(dest);CGImageRelease(im);CGContextRelease(ctx);CVPixelBufferUnlockBaseAddress(b,kCVPixelBufferLock_ReadOnly);
}
int main(int argc,const char** argv){@autoreleasepool{
 if(argc<5)return 2;setup();NSString *file=@(argv[1]);int start=atoi(argv[2]),count=atoi(argv[3]);W=atoi(argv[4]);H=W*16/9;
 if([[NSFileManager defaultManager]fileExistsAtPath:file])return 3;
 NSDictionary* attrs=@{(id)kCVPixelBufferPixelFormatTypeKey:@(kCVPixelFormatType_32BGRA),(id)kCVPixelBufferWidthKey:@(W),(id)kCVPixelBufferHeightKey:@(H),(id)kCVPixelBufferMetalCompatibilityKey:@YES,(id)kCVPixelBufferIOSurfacePropertiesKey:@{}};
 if(count==0){CVPixelBufferRef b;CVPixelBufferCreate(NULL,W,H,kCVPixelFormatType_32BGRA,(__bridge CFDictionaryRef)attrs,&b);frame(b,start,argc>5);still(b,file);CVPixelBufferRelease(b);return 0;}
 NSError *err=nil;AVAssetWriter* wr=[[AVAssetWriter alloc]initWithURL:[NSURL fileURLWithPath:file] fileType:AVFileTypeMPEG4 error:&err];
 auto set=@{AVVideoWidthKey:@(W),AVVideoHeightKey:@(H),AVVideoCodecKey:AVVideoCodecTypeH264,AVVideoColorPropertiesKey:@{AVVideoColorPrimariesKey:AVVideoColorPrimaries_ITU_R_709_2,AVVideoTransferFunctionKey:AVVideoTransferFunction_ITU_R_709_2,AVVideoYCbCrMatrixKey:AVVideoYCbCrMatrix_ITU_R_709_2}, AVVideoCompressionPropertiesKey:@{AVVideoAverageBitRateKey:@(W>1600?21000000:4500000),AVVideoProfileLevelKey:AVVideoProfileLevelH264HighAutoLevel,AVVideoExpectedSourceFrameRateKey:@60,AVVideoMaxKeyFrameIntervalKey:@120,AVVideoAllowFrameReorderingKey:@NO}};
 auto input=[AVAssetWriterInput assetWriterInputWithMediaType:AVMediaTypeVideo outputSettings:set];
 auto adapter=[AVAssetWriterInputPixelBufferAdaptor assetWriterInputPixelBufferAdaptorWithAssetWriterInput:input sourcePixelBufferAttributes:attrs];[wr addInput:input];if(![wr startWriting]){NSLog(@"%@",wr.error);return 4;}[wr startSessionAtSourceTime:kCMTimeZero];
 auto begin=chrono::steady_clock::now();
 for(int i=0;i<count;i++){@autoreleasepool{
 while(!input.readyForMoreMediaData){if(wr.status==AVAssetWriterStatusFailed){NSLog(@"%@",wr.error);return 5;}[NSThread sleepForTimeInterval:.002];}
 CVPixelBufferRef b=NULL;if(CVPixelBufferPoolCreatePixelBuffer(NULL,adapter.pixelBufferPool,&b)!=kCVReturnSuccess)abort();
 frame(b,start+i,false);
 if(![adapter appendPixelBuffer:b withPresentationTime:CMTimeMake(i,60)]){NSLog(@"%@",wr.error);return 6;}CVPixelBufferRelease(b);
 if(i%300==0||i==count-1){fprintf(stderr,"%d/%d %.1fs\n",i+1,count,chrono::duration<double>(chrono::steady_clock::now()-begin).count());}
 }}
 [wr endSessionAtSourceTime:CMTimeMake(count,60)];[input markAsFinished];auto sem=dispatch_semaphore_create(0);[wr finishWritingWithCompletionHandler:^{dispatch_semaphore_signal(sem);}];dispatch_semaphore_wait(sem,DISPATCH_TIME_FOREVER);
 if(wr.status!=AVAssetWriterStatusCompleted){NSLog(@"%@",wr.error);return 7;}return 0;
}}
