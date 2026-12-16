function estimate(goal,hours,sales,tier){
  const args=[goal,hours,sales,tier];
  if(args.some(x=>x==null||String(x).trim()===''))throw new Error('Enter all four values.');
  [goal,hours,sales,tier]=args.map(Number);
  if(![goal,hours,sales,tier].every(Number.isFinite)||goal<=0||hours<=0||sales<0||![1,2,3,4].includes(tier))throw new Error('Use positive hours and target, nonnegative sales, and a tier from 1 to 4.');
  const target=goal*hours,percent=sales/target*100;
  if(!Number.isFinite(percent)||!Number.isFinite(target)||target<=0)throw new Error('Enter amounts within a valid range.');
  const base=sales>=target*1.5?300:sales>=target*1.25?200:sales>=target?100:0;
  return {target,percent,base,tier,bonus:base*tier};
}
if(typeof module!=='undefined')module.exports=estimate;
