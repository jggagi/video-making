const fs=require('node:fs'),{createCanvas,loadImage,GlobalFonts,Path2D}=require('@napi-rs/canvas');
const [aspect,what,start='0',finish='2880',preview='0']=process.argv.slice(2),tall=aspect==='p',cover=what==='cover';
const W=tall?900:1600,H=tall?(cover?1200:1600):900,scale=Number(preview)||2.4;
const film=createCanvas(Math.round(W*scale),Math.round(H*scale)),c=film.getContext('2d');
let town,memory,sets,now,frame;
const sequence=JSON.parse(fs.readFileSync('timeline.json')),session=Date.now();
const fonts=[['/System/Library/Fonts/STHeiti Medium.ttc','hei'],['/System/Library/Fonts/Supplemental/Songti.ttc','song']];
for (let [f,n] of fonts){if(fs.existsSync(f))GlobalFonts.registerFromPath(f,n)}
const src=['art.js','action.js','scene.js','ending.js','cut.js'].map(x=>fs.readFileSync(x,'utf8')).join('\n');
async function main(){
 [town,memory,sets]=await Promise.all(['town.png','memories.png','sets.png'].map(x=>loadImage(x)));
 const {drawFilm,poster}=eval("\x27use strict\x27;"+src+';({drawFilm,poster})')
 if(cover){poster();fs.writeFileSync(start,film.toBuffer('image/png'));return}
 if(what==='still'){for (let num of start.split(',')){frame=Number(num);now=frame/24;drawFilm();fs.writeFileSync(finish+'/'+aspect+frame+'.jpg',film.toBuffer('image/jpeg',93))}return}
 for(frame=+start;frame<+finish;frame++){
   now=frame/24;drawFilm();
   let rgba=film.data(),offset=0;
   while(offset<rgba.length){try{offset+=fs.writeSync(1,rgba,offset,rgba.length-offset)}catch(e){if(e.code!=='EAGAIN')throw e;Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,2)}}
   if(frame%240===239)console.error(aspect,frame+1,((Date.now()-session)/1000).toFixed(1),Math.round(process.memoryUsage().rss/1048576));
 }
}
main().catch(e=>{console.error(e);process.exitCode=1})
