import hashlib,io,json,os,pathlib,re,subprocess,sys,tarfile,time,urllib.parse,urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1];T=ROOT/'.ci-tmp';T.mkdir(exist_ok=True)
URL='https://github.com/dagger/dagger/releases/download/v0.21.12/dagger_v0.21.12_linux_amd64.tar.gz'
SIZE=22230385;SHA='1c8a2949b461c488506e5e668d6e3a0ff3b90ad588fb151f9a8fe77845bc9d7f'
ENV=dict(os.environ)
for key in list(ENV):
    if key.startswith('DAGGER_CLOUD_') or key.startswith('OTEL_EXPORTER_') or key in ['OPENAI_API_KEY','ANTHROPIC_API_KEY','GEMINI_API_KEY','SOCIALMEDIASCRAPER_API_KEY']:
        ENV.pop(key)
ENV['_EXPERIMENTAL_DAGGER_RUNNER_HOST']='image://registry.dagger.io/engine:v0.21.12'
ENV['DAGGER_PROGRESS']='plain';ENV['NO_COLOR']='1'
ENV['SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS']='false';ENV['SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD']='0'
REF=sys.argv[1] if len(sys.argv)>1 else '.'
if REF not in ['.','github.com/shisan12323/socialmediascraper-dagger@v0.1.0']:raise ValueError('Only local source or this exact public version is allowed')
checks=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(name)
    print('DAGGER_CHECK '+name,flush=True)
def critical():
    return {str(f.relative_to(ROOT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in (ROOT/'src').rglob('*') if f.is_file() and '__pycache__' not in f.parts}
check('Cloud engine env absent and explicit local image runner',not any(k.startswith('DAGGER_CLOUD_') for k in ENV) and ENV['_EXPERIMENTAL_DAGGER_RUNNER_HOST'].startswith('image://'))
with urllib.request.urlopen(URL,timeout=120) as r:b=r.read(SIZE+1)
check('official stable CLI fixed size and SHA256',len(b)==SIZE and hashlib.sha256(b).hexdigest()==SHA)
a=tarfile.open(fileobj=io.BytesIO(b),mode='r:gz');member=next(x for x in a.getmembers() if x.name=='dagger' and x.isfile());exe=T/'dagger';exe.write_bytes(a.extractfile(member).read());exe.chmod(0o755)
version=subprocess.check_output([str(exe),'version'],text=True,env=ENV).strip();check('actual Dagger stable version', 'v0.21.12' in version)
docker=subprocess.check_output(['docker','info','--format','{{.ServerVersion}}'],text=True).strip();check('real local Docker Engine available',bool(docker))
before=critical()
def safe_diagnostics(text):
    def url(m):
        value=m.group(0)
        try:
            p=urllib.parse.urlsplit(value)
            netloc=p.netloc.rsplit('@',1)[-1]
            return urllib.parse.urlunsplit((p.scheme,netloc,p.path,'REDACTED' if p.query else '', ''))
        except ValueError:return '[URL_REDACTED]'
    text=re.sub(r'https?://[^\s<>"\']+',url,text)
    return re.sub(r'(?i)((?:authorization|[A-Z_]*TOKEN|[A-Z_]*PASSWORD|[A-Z_]*SECRET)\s*[:=]\s*)[^\s,;]+',r'\1[REDACTED]',text)
def call(*args,good=True):
    start=time.monotonic();p=subprocess.run([str(exe),'-m',REF,*args],cwd=ROOT,env=ENV,text=True,capture_output=True,timeout=1200)
    # Save bounded diagnostics only; no token/query/header dumping. No Cloud or provider secrets supplied.
    diagnostic=safe_diagnostics(p.stderr)
    (T/'last-stderr.txt').write_text(diagnostic[-200000:])
    if good and p.returncode:
        print(diagnostic[-30000:],flush=True);raise AssertionError('Native Dagger command failed: '+repr(args))
    if not good and not p.returncode:raise AssertionError('Unexpected successful invalid command: '+repr(args))
    print('DAGGER_CALL '+json.dumps({'arguments':list(args),'exitCode':p.returncode,'elapsedSeconds':round(time.monotonic()-start,3)}),flush=True)
    return p
p=call('call','--help');check('actual module exposes search inspect preview verify',all(x in p.stdout for x in ['search','inspect','preview','verify']))
p=call('call','verify');check('native non-root original18 MCP assertions','HOMEBREW_MCP_PREVIEW_OK checks=18' in p.stdout and 'DAGGER_CLIENT_RUNTIME' in p.stdout)
print(p.stdout,flush=True)
client=json.loads(next(l.split('DAGGER_CLIENT_RUNTIME ',1)[1] for l in p.stdout.splitlines() if l.startswith('DAGGER_CLIENT_RUNTIME ')));module=json.loads(next(l.split('DAGGER_MODULE_RUNTIME ',1)[1] for l in p.stdout.splitlines() if l.startswith('DAGGER_MODULE_RUNTIME ')))
check('actual client UID1000 linux x64',client['uid']==1000 and client['platform']=='linux' and client['arch']=='x64')
p=call('call','search','--query','instagram profile','--limit','3');s=json.loads(p.stdout);check('actual Dagger-to-stdio catalog search',s['ok'] and s['request_sent'] is False and 'instagram_search_profiles' in p.stdout)
p=call('call','inspect','--operation-id','tiktok_profile');check('actual operation inspection',json.loads(p.stdout)['request_sent'] is False)
f=T/'参数 with spaces.json';f.write_text(json.dumps({'handle':'例子🌱'},ensure_ascii=False))
p=call('call','preview','--operation-id','tiktok_profile','--parameters',str(f));s=json.loads(p.stdout)
check('typed File Unicode/spaces preview round trip',s['request_sent'] is False and urllib.parse.parse_qs(urllib.parse.urlparse(s['url']).query).get('handle')==['例子🌱'])
call('call','inspect','--operation-id','not_a_real_operation',good=False);check('unknown operation yields native failure',True)
bad=T/'array.json';bad.write_text('[1]');call('call','preview','--operation-id','tiktok_profile','--parameters',str(bad),good=False);check('array parameter File rejected',True)
large=T/'large.json';large.write_bytes(b' '*65537);call('call','preview','--operation-id','tiktok_profile','--parameters',str(large),good=False);check('oversized typed File rejected',True)
utf=T/'invalid-utf8.json';utf.write_bytes(b'{"handle":"\xff"}');call('call','preview','--operation-id','tiktok_profile','--parameters',str(utf),good=False);check('invalid UTF8 File rejected',True)
call('call','execute',good=False);check('no public execute function',True)
check('handwritten module and copied Node runtime bytes unchanged',critical()==before)
# Record generated metadata changes rather than pretending they were part of a source commit.
changes=subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).splitlines()
result={'checks':checks,'version':version,'docker':docker,'sourceCommit':os.environ['GITHUB_SHA'],'localRunnerHost':ENV['_EXPERIMENTAL_DAGGER_RUNNER_HOST'],'cloudEngineEnvPresent':False,'client':client,'module':module,'originalSdkAssertions':18,'providerCalls':0,'modelCalls':0,'paidCalls':0,'networkNamespaceIsolationVerified':False,'browserUsed':False,'sourceCriticalHashes':before,'generatedWorkspaceChanges':changes,'tagCreated':False,'moduleReference':REF,'remoteModuleInvocationVerified':REF!='.','indexPublished':False}
(T/'native-proof.json').write_text(json.dumps(result,indent=2)+'\n')
print(('DAGGER_REMOTE_VERIFIED ' if REF!='.' else 'DAGGER_NATIVE_VERIFIED ')+json.dumps(result),flush=True)
