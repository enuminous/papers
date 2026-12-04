import {readFileSync} from "node:fs";
const [a,b]=process.argv.slice(2).map(p=>JSON.parse(readFileSync(p,"utf8")));
let checks=0;
function compare(a,b,path){
 if(typeof a==="number"&&typeof b==="number"){
  const exact=Number.isInteger(a)&&Number.isInteger(b);
  if(!Number.isFinite(a)||!Number.isFinite(b)||(exact?a!==b:Math.abs(a-b)>1e-7))throw Error(path+": "+a+" vs "+b);
 }else if(a&&b&&typeof a==="object"&&typeof b==="object"){
  if(Array.isArray(a)!==Array.isArray(b)||JSON.stringify(Object.keys(a).sort())!==JSON.stringify(Object.keys(b).sort()))throw Error(path+": keys differ");
  for(const k of Object.keys(a))compare(a[k],b[k],path+"."+k);
 }else if(a!==b)throw Error(path+": values differ");
 checks++;
}
compare(a,b,"results");if(a.failures!==0||b.failures!==0)throw Error("failed assertions");
console.log(JSON.stringify({replay:"PASS",comparisons:checks,assertions:b.assertions,physicalHardware:"NOT RUN"},null,2));
