const el = id => document.getElementById(id);
const jobs = [
  ['A silent button','Click Add. Can you get the counter to increase exactly once per click?',
   'document.getElementById("[?]")',['save','add','Add'],
   'Inspect the button in the Elements panel.','Compare the id letter by letter.',
   'The button has id="add". The lookup must match its case. Click twice to confirm two additions.'],
  ['A missing picture','Make the park illustration appear. Check the file name in the folder.',
   'image.src = "[?]"',['parks.svg','park.png','park.svg'],
   'Try the Network panel or open the folder.','Look at the ending as well as the name.',
   'The file is park.svg. A plural name or different extension points somewhere else.'],
  ['A very wide phone','Make the entire park name visible inside the narrow frame without scrolling sideways.',
   'card.style.width = "[?]"',['460px','100%','300px'],
   'Scroll inside the frame.','Which unit follows the width of the parent?',
   '100% follows the available width. Border-box sizing keeps padding inside that width.'],
  ['Some expensive parking','Each car pays $4. Make the total correct for any number of cars.',
   'total = cars [?] 4',['+','*','-'],
   'Would adding four once work for two cars?','Try zero, one and three cars.',
   'Multiply by four. Three cars cost $12 and zero cars cost $0.'],
  ['The forgetful shortlist','Save River Walk, then reload the park panel. Make the saved choice come back.',
   'storage.get("[?]")',['parks','park','Park'],
   'Find the key used when saving.','The write uses storage.set("park", "River Walk").',
   'Read the same key, park. This simulated store survives panel reloads only. Try the real shortlist next.']
];
const done = new Set();
let i = 0, check;
jobs.forEach(([name],n)=>el('job').add(new Option((n+1)+'. '+name,n)));
function draw(){
  const demo=el('demo'), v=el('edit').value;
  el('result').textContent='';
  el('line').textContent=jobs[i][2].replace('?',v);
  if(i===0){
    demo.innerHTML='<button id="add">Add</button> <output id="count">0</output>';
    el(v)?.addEventListener('click',()=>el('count').value=Number(el('count').value)+1);
    check=()=>Number(el('count').value)>0;
  } else if(i===1){
    demo.innerHTML='<img alt="River Walk landscape">';
    demo.firstChild.src=v;
    check=()=>demo.firstChild.naturalWidth>0;
  } else if(i===2){
    demo.innerHTML='<div id="phone"><div class="name">River Walk and the riverside picnic area</div></div>';
    el('phone').firstChild.style.width=v;
    check=()=>el('phone').scrollWidth<=el('phone').clientWidth;
  } else if(i===3){
    const cost=n=>v==='+'?n+4:v==='*'?n*4:n-4;
    demo.textContent=[0,1,3].map(n=>n+' cars = $'+cost(n)).join(' · ');
    check=()=>[0,1,3].every(n=>cost(n)===n*4);
  } else {
    const storage=new Map();
    demo.innerHTML='<button id="savePark">Save River Walk</button> <button id="reload">Reload panel</button> <output id="saved">Empty</output>';
    let restored=false;
    el('savePark').onclick=()=>{storage.set('park','River Walk');el('saved').value='Saved for now';restored=false};
    el('reload').onclick=()=>{el('saved').value=storage.get(v)||'Empty';restored=el('saved').value==='River Walk'};
    check=()=>restored;
  }
}
function begin(){
  i=Number(el('job').value);
  const [name,task,line,options,...tips]=jobs[i];
  el('title').textContent=name;
  el('task').textContent=task;
  el('edit').replaceChildren(...options.map(x=>new Option(x,x)));
  el('hints').replaceChildren(...tips.map((tip,n)=>{
    const box=document.createElement('details'), title=document.createElement('summary');
    title.textContent=['First hint','Another clue','Walk through the fix'][n];
    box.append(title,tip);return box;
  }));
  draw();
}
el('test').onclick=()=>{
  const ok=check();
  if(ok)done.add(i);
  el('result').textContent=ok?'That worked. Can you explain why?':'Try the action again with your current value, or open a hint.';
  el('progress').textContent=done.size+' of 5 repairs solved this session.';
};
el('job').onchange=begin;
el('edit').onchange=draw;
el('reset').onclick=begin;
el('next').onclick=()=>{el('job').value=(i+1)%jobs.length;begin();el('job').focus()};
begin();
