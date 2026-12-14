// একটা হাড়ের content.js চালিয়ে REG, PARTS, MUS_REG, STR JSON হিসেবে দেয় (joint পেজ এগুলো জোড়া লাগায়)
// ব্যবহার: node tools/dump_bone.js bones/femur/content.js
const fs=require('fs'),vm=require('vm');
const ctx={window:{},location:{hash:''},console};vm.createContext(ctx);
const core=process.argv[2].replace('content.js','data/core.js');if(fs.existsSync(core))vm.runInContext(fs.readFileSync(core,'utf8'),ctx);ctx.D=ctx.window.DATA;
vm.runInContext(fs.readFileSync(process.argv[2],'utf8'),ctx);
const B=ctx.window.BONE;
const pick=o=>o?JSON.parse(JSON.stringify(o)):{};
console.log(JSON.stringify({REG:pick(B.REG),PARTS:pick(B.PARTS),MUS_REG:pick(B.MUS_REG),STR:pick(B.STR),JOINTS:pick(B.JOINTS)}));
