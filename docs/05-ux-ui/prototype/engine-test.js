function runTests(createDemo){
 const tests=[],run=(name,fn)=>{try{fn();tests.push({name,ok:true})}catch(e){tests.push({name,ok:false,error:e.message})}},assert=v=>{if(!v)throw Error("Assertion")},reject=f=>{let yes=false;try{f()}catch{yes=true}assert(yes)},d=createDemo(),cmd=(a,id,v)=>d.command(a,id,v),id="REP-001",login=r=>cmd("login",null,r);
 run("Réception",()=>{login("R");reject(()=>cmd("create",null,"D1"));reject(()=>cmd("create",null,"D3"));assert(cmd("create",null,"D2")==="REP-003");cmd("assign",id);reject(()=>cmd("assign",id))});
 run("Accord et diagnostic",()=>{login("T");reject(()=>cmd("diagnose",id,"Panne"));login("C");reject(()=>d.get("REP-002"));cmd("consent",id);login("T");cmd("diagnose",id,"Écran");reject(()=>cmd("diagnose",id,"Bis"))});
 run("Devis et lot atomique",()=>{login("R");reject(()=>cmd("draft",id,5000));cmd("draft",id,0);cmd("submit",id);login("C");cmd("accept",id);reject(()=>cmd("accept",id));assert(d.find(id).phase==="ATTENTE_PIECES"&&d.s.parts[0].reserved===0);login("S");cmd("entry","P2",1);cmd("reserve",id);assert(d.s.parts[0].reserved===1&&d.s.parts[1].reserved===1)});
 run("Sortie et tests",()=>{login("T");reject(()=>cmd("start",id));cmd("plan",id);login("S");cmd("issue",id);assert(d.s.parts[0].physical===2&&d.s.parts[0].reserved===0);login("T");cmd("start",id);cmd("end",id);reject(()=>cmd("success",id));cmd("test",id,0);cmd("test",id,1);cmd("success",id)});
 run("Finance et clôture",()=>{login("R");reject(()=>cmd("pay",id,75000));cmd("finalize",id);reject(()=>cmd("pay",id,50000));reject(()=>cmd("return",id));cmd("pay",id,75000);reject(()=>cmd("pay",id,75000));cmd("return",id);reject(()=>cmd("return",id));assert(d.find(id).returned)});
 run("Correction G",()=>{reject(()=>cmd("correct",id,"Démo"));login("G");cmd("correct",id,"Démo");assert(d.find(id).returned&&d.find(id).paid===0)});
 run("Zéro sans paiement",()=>{d.reset();login("R");cmd("finish",id);cmd("finalize",id);reject(()=>cmd("pay",id,0));cmd("return",id);assert(d.find(id).returned)});
 run("Devis expiré",()=>{d.reset();login("R");cmd("assign",id);login("C");cmd("consent",id);login("T");cmd("diagnose",id,"Démo");login("G");cmd("draft",id,5000);assert(d.find(id).quote.total===70000);cmd("submit",id);cmd("expire",id);login("C");reject(()=>cmd("accept",id))});
 return tests;
}
const results=runTests(createDemo);console.table(results);if(results.some(x=>!x.ok))throw Error('Échec des tests prototype');
