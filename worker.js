async function asset(path) {
  const response = await fetch(path);
  if (!response.ok) throw Error('Could not load '+path);
  return response;
}
async function init(){
  importScripts('py/pyodide.js');
  const [py, archive, code]=await Promise.all([
    loadPyodide({indexURL:new URL('py/',self.location.href).href}),
    asset('engine.zip').then(r=>r.arrayBuffer()),asset('bridge.py').then(r=>r.text())]);
  py.unpackArchive(new Uint8Array(archive),'zip');
  py.runPython(code);
  return [py.globals.get('compute_chart'),py.globals.get('overview')];
}
let ready;
onmessage=async ({data:{id,payload}})=>{
  try{
    ready ||= init();
    const compute=(await ready)[payload.overview?1:0]; delete payload.overview;
    postMessage({id,value:JSON.parse(compute(JSON.stringify(payload)))});
  }catch(e){postMessage({id,error:e.message.trim().split('\n').pop()})}
}
