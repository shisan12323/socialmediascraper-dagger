// MIT. Run the unchanged original client assertions as the non-root container user.
'use strict';
const assert=require('node:assert/strict'),{spawnSync}=require('node:child_process');
assert.equal(process.platform,'linux');assert.equal(process.arch,'x64');assert.equal(process.getuid(),1000);
const result=spawnSync(process.execPath,['/opt/client/smoke.cjs','/usr/local/bin/socialmediascraper-mcp-offline'],{encoding:'utf8',timeout:90000,killSignal:'SIGKILL',maxBuffer:4*1024*1024,env:{PATH:process.env.PATH,LANG:'C.UTF-8',SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS:'false',SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD:'0'}});
if(result.error||result.status!==0){process.stderr.write(result.stderr||'Original self-test failed');process.exitCode=1;}else{
console.log('DAGGER_CLIENT_RUNTIME '+JSON.stringify({node:process.versions.node,uid:process.getuid(),platform:process.platform,arch:process.arch,archive_version:'0.1.1',server_info_version:'0.1.0',paidCalls:0,providerKeys:0}));
process.stdout.write(result.stdout);
}
