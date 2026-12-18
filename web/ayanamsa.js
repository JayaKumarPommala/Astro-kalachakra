// Isolated, mean Lahiri approximation. No sky observations or live ephemeris.
// Lahiri mean J2000 reference in degrees. IAU 2006 general precession p_A (arcseconds).
function referenceFrame(birth,method,manual){
 if(method==='manual'){
  if(!String(manual??'').trim()||!Number.isFinite(Number(manual)))throw Error('Supply a numeric reference offset.')
  return {method,degrees:Number(manual)}
 }
 if(method!=='lahiri')throw Error('Choose a reference frame.')
 if(!/(?:Z|[+-]\d\d:\d\d)$/.test(birth))throw Error('Include the UTC offset in the birth time.')
 const ms=Date.parse(birth)
 if(!(ms>=Date.UTC(1800,0)&&ms<Date.UTC(2201,0)))throw Error('Automatic mean Lahiri covers 1800–2200. Select a manual offset for other years.')
 const t=(ms-Date.UTC(2000,0,1,12))/3155760000000
 const p=t*(5028.796195+t*(1.1054348+t*(0.00007964+t*(-0.000023857-0.0000000383*t))))
 return {method,degrees:23.8570923254552+p/3600,epoch:'birth UTC approximating TT',precession:'IAU 2006 pA',nutation:false}
}
function injectedInputs(form){
 const input=Object.fromEntries(new FormData(form))
 const frame=referenceFrame(input.birth,$('frameChoice').value,form.offset.value)
 input.offset=String(frame.degrees)
 input.reference_provider=frame
 $('frameValue').textContent=(frame.method==='manual'?'Manual':'Approximate mean Lahiri')+' · '+frame.degrees.toFixed(7)+'° at birth. Used for Lagna only. Planetary longitudes already use the model’s sidereal frame.'
 return input
}
