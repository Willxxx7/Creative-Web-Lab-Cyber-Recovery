export const names=["Network connectivity","Firewall protection","Database integrity","Endpoint security","Authentication","System integrity"];
export const stages=[["SYSTEM LOCKDOWN","#ff4055","Initiate diagnostics"],["DIAGNOSTICS COMPLETE","#ffad32","Repair system"],["SYSTEM REPAIR COMPLETE","#ffbf45","Activate resolution protocol"],["RESOLUTION PROTOCOL ACTIVE","#38bdf8","Verify subsystems"],["SYSTEM INTEGRITY VERIFIED","#2dd4bf","Restore access"],["ALL SYSTEMS BACK ONLINE","#4ade80","Recovery complete"]];
export function initial(){return {stage:0,passed:0,progress:0,events:[]}}
export function advance(state){if(state.stage>=5)return state;const stage=state.stage+1;return {...state,stage,passed:stage>=4?6:0,progress:100}}
