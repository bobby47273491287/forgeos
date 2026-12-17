// Cloudflare Pages advanced mode. The release manifest is supplied at packaging time.
const release = RELEASE_MANIFEST
const base = 'https://github.com/bobby47273491287/forgeos/releases/download/' + release.tag + '/'
const primary = {
  file:release.file, sha:release.sha,
  size:release.sizes.reduce((a,b)=>a+b,0),
  spans:release.sizes.map((size,i)=>[i,0,size])
}

export default {
  async fetch(request, env) {
    const path = new URL(request.url).pathname
    const image = [primary,...(release.editions || []),...(release.current || [])].find(item=>path==='/download/'+item.file)
    if (!image) return env.ASSETS.fetch(request)
    const {file, size:total, sha, spans, deltaSize} = image
    const etag = '"' + sha + '"'
    if (!['GET','HEAD'].includes(request.method)) return new Response(null,{status:405, headers:{Allow:'GET, HEAD'}})
    const headers = new Headers({
      'Content-Type':'application/octet-stream',
      'Content-Disposition':'attachment; filename="' + file + '"',
      'Accept-Ranges':'bytes', 'ETag':etag, 'Cache-Control':'no-store, no-transform',
      'X-Content-Type-Options':'nosniff', 'Referrer-Policy':'no-referrer'
    })
    let start = 0, end = total-1, status = 200
    const range = request.headers.get('Range')
    const check = request.headers.get('If-Range')
    if (range && (!check || check === etag)) {
      const m = /^bytes=(\d*)-(\d*)$/.exec(range)
      if (m && (m[1] || m[2])) {
        start = m[1] ? Number(m[1]) : Math.max(0,total-Number(m[2]))
        if (m[1] && m[2]) end = Math.min(end,Number(m[2]))
      } else start = total
      if (start > end) return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+total}})
      headers.set('Content-Range', 'bytes '+start+'-'+end+'/'+total)
      status = 206
    }
    const length = end-start+1
    headers.set('Content-Length',String(length))
    if (request.method === 'HEAD') return new Response(null,{headers,status})
    const slices = []
    let offset = 0
    // Spans point to the four immutable KDE parts or this edition's additional data.
    for (const [part,sourceOffset,count] of spans) {
      const a = Math.max(start-offset,0), b = Math.min(end-offset,count-1)
      if (a<=b) {
        const extra = part === release.sizes.length
        const size = extra ? deltaSize : release.sizes[part]
        const url = base + (extra ? file+'.delta' : release.file+'.'+String(part+1).padStart(3,'0'))
        slices.push({url,a:a+sourceOffset,b:b+sourceOffset,size})
      }
      offset += count
    }
    async function open({url,a,b,size}) {
      const r = await fetch(url,{headers:{Range:'bytes='+a+'-'+b,'Accept-Encoding':'identity','User-Agent':'ForgeOS-ISO/1.0'},redirect:'follow'})
      const valid = r.status===206 && r.headers.get('Content-Range')==='bytes '+a+'-'+b+'/'+size
      if ((!valid && !(r.status===200 && a===0 && b===size-1)) || Number(r.headers.get('Content-Length'))!==b-a+1) {
        await r.body?.cancel()
        throw new Error('Release part unavailable')
      }
      return r.body
    }
    let body
    try { body = await open(slices[0]) }
    catch { return new Response('Download temporarily unavailable. Please retry or read the installation guide.',{status:502}) }
    const {readable,writable} = new FixedLengthStream(length)
    async function pump() {
      for (let i=0;i<slices.length;i++) {
        if (i) body=await open(slices[i])
        await body.pipeTo(writable,{preventClose:i<slices.length-1})
      }
    }
    pump().catch(err=>writable.abort(err).catch(()=>{}))
    return new Response(readable,{headers,status})
  }
}
