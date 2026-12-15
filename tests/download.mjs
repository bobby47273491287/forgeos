import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const src=readFileSync(new URL('../scripts/download-worker.js',import.meta.url),'utf8')
const manifest={file:'test.iso',tag:'trial',sizes:[4,4,2],sha:'abc'}
const code=src.replace('RELEASE_MANIFEST',JSON.stringify(manifest))
const {default:worker}=await import('data:text/javascript;base64,'+Buffer.from(code).toString('base64'))
globalThis.FixedLengthStream=class extends TransformStream {constructor(){super()}}
globalThis.fetch=async (url,{headers})=>{
  const part=['abcd','efgh','ij'][Number(url.slice(-3))-1]
  const [a,b]=headers.Range.slice(6).split('-').map(Number)
  return new Response(part.slice(a,b+1),{status:206,headers:{'content-length':String(b-a+1),'content-range':'bytes '+a+'-'+b+'/'+part.length}})
}
for(const [range,status,expected] of [[null,200,'abcdefghij'],['bytes=2-8',206,'cdefghi'],['bytes=-3',206,'hij'],['bytes=3-',206,'defghij'],['bytes=8-55',206,'ij'],['bytes=10-',416,''],['bytes=5-2',416,'']]){
 const r=await worker.fetch(new Request('https://example.org/download/test.iso',{headers:range?{Range:range}:{}}))
 assert.equal(r.status,status)
 assert.equal(await r.text(),expected)
}
console.log('Full stream, cross-part ranges, suffixes, resume and invalid ranges passed')
