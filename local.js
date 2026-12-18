const engine = new Worker('worker.js');
let nextJob=0, failed=false;
const jobs = new Map();
engine.onerror=()=>{
  failed=true;
  for(const {reject} of jobs.values())reject(Error('Unable to load the calculation engine. Reload the page to retry.'));
  jobs.clear();
};
engine.onmessage=({data:{id,value,error}})=>{
  const job=jobs.get(id);jobs.delete(id);
  if(error)job.reject(Error(error));else job.resolve(value);
};
function localChart(payload){
  if(failed)return Promise.reject(Error('Reload the page to restart the engine.'));
  const id=++nextJob;
  return new Promise((resolve,reject)=>{
    jobs.set(id,{resolve,reject});
    engine.postMessage({id,payload});
  });
}
