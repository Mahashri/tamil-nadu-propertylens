const API = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
async function request(path, options={}) {
 const res = await fetch(`${API}${path}`, options)
 if (!res.ok) { let msg=`Request failed (${res.status})`; try { const d=await res.json(); msg=d.detail || msg } catch {}; throw new Error(msg) }
 return res.json()
}
export const api = {
 health:()=>request('/api/health'), summary:()=>request('/api/analytics/summary'),
 localities:()=>request('/api/analytics/localities'), distribution:()=>request('/api/analytics/distribution'),
 quality:()=>request('/api/quality/report'), properties:(p={})=>request(`/api/properties?${new URLSearchParams(p)}`),
 getProperty:id=>request(`/api/properties/${encodeURIComponent(id)}`),
 create:d=>request('/api/properties',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}),
 update:(id,d)=>request(`/api/properties/${encodeURIComponent(id)}`,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}),
 remove:id=>request(`/api/properties/${encodeURIComponent(id)}`,{method:'DELETE'}),
 predictionStatus:()=>request('/api/prediction/status'),
 predict:d=>request('/api/prediction/predict',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)})
}
export const API_BASE=API
