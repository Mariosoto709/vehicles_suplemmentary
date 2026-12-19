/* Archived method provenance only; no objective evaluation or solution transfer. */
window.renderEpsilonEmptyState=({view,records,current,key,seed})=>{
 const plot=document.getElementById('pareto');let note=document.getElementById('epsilon-empty-status');
 if(!note){note=document.createElement('p');note.id='epsilon-empty-status';note.className='mini';note.setAttribute('role','status');plot.after(note)}
 note.hidden=true;note.textContent='';
 if(view!=='epsilon_constraint'||records.length||!current)return;
 const id=key+'-'+seed,e=window.VEHICLES_EPSILON_STATUS?.cases?.[id];
 const count=current.fronts.find(f=>f.key.endsWith('/epsilon_constraint'))?.points.length;
 if(count!==0)return;
 const n=x=>Number(x).toLocaleString('en-US',{maximumFractionDigits:8});
 plot.innerHTML='<text x="60" y="100" class="axislabel">No archived epsilon-feasible solutions</text>';
 note.hidden=false;
 note.textContent=e?`${id}: ${e.completed_jobs} epsilon searches completed; ${e.attained_targets}/${e.jobs.length} targets reached. H bounds: ${e.jobs.map(j=>n(j.epsilon)).join('; ')}. The searches kept ${e.exploration_appearances} appearances (${e.distinct_exploration_solutions} distinct solutions), but none met these bounds. B keeps ${e.front_counts.B} solutions with fixed tours and order; C keeps ${e.front_counts.C} nondominated solutions from the union of methods. Not reaching a bound does not prove it is infeasible.`:
 `${id}: the epsilon-constraint archive has no feasible solutions. B and C results belong to other strategies.`;
};
