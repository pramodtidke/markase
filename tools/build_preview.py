# Bundles every page into ONE self-contained file for a claude.ai artifact preview (artifacts cannot serve multiple files).
# Links between pages are intercepted inside an iframe. Run from anywhere: python3 tools/build_preview.py [output_path]
import json,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=sys.argv[1] if len(sys.argv)>1 else '/mnt/user-data/outputs/markase-full-preview.html'
names=[]
for root,dirs,files in os.walk(R):
    dirs[:]=[d for d in dirs if d not in('tools','sites','.github','.stage')]
    for f in files:
        if f.endswith('.html') and f!='404.html':names.append(os.path.relpath(os.path.join(root,f),R).replace(os.sep,'/')[:-5])
names.sort();names.remove('index');names.insert(0,'index')
d={n:open(f'{R}/{n}.html',encoding='utf8').read() for n in names}
data=json.dumps(d).replace('</','<\\/')
html=r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Markase – Full site preview</title>
<style>html,body{margin:0;height:100%;background:#0A0706}iframe{position:fixed;inset:0;width:100%;height:100%;border:0;background:#0A0706}</style></head>
<body><iframe id="f" title="Markase site"></iframe>
<script>
var P=__DATA__;
var f=document.getElementById('f'),cur=null;
function show(name,anchor,push){
  if(!P[name])name='index';
  var go=function(){if(anchor){try{var d=f.contentDocument,e=d.getElementById(anchor);if(e)e.scrollIntoView()}catch(x){}}else{try{f.contentWindow.scrollTo(0,0)}catch(x){}}};
  if(cur===name){go();return}
  cur=name;
  f.onload=function(){
    var d=f.contentDocument;
    d.addEventListener('click',function(ev){
      var a=ev.target.closest&&ev.target.closest('a[href]');if(!a)return;
      var h=a.getAttribute('href')||'';
      if(/^(https?:|mailto:|tel:|sms:|javascript:)/i.test(h))return;
      var u=h.charAt(0)==='#'?null:new URL(h,'http://x/'+name+'.html');var k=u?u.pathname.slice(1).replace(/\.html$/,''):'';
      if(u&&k==='')k='index';
      if(u&&P[k]){ev.preventDefault();show(k,u.hash.slice(1),true)}
      else if(h.charAt(0)==='#'&&h.length>1){ev.preventDefault();var e=d.getElementById(h.slice(1));if(e)e.scrollIntoView()}
    },true);
    setTimeout(go,150);
  };
  f.srcdoc=P[name];
  if(push){try{history.replaceState(null,'','#'+(name==='index'?'':name.replace(/\//g,'--')))}catch(x){}}
}
function hk(){return (location.hash||'').slice(1).replace(/--/g,'/')}
var h=hk();show(h&&P[h]?h:'index','',false);
window.addEventListener('hashchange',function(){var n=hk();show(P[n]?n:'index','',false)});
</script></body></html>'''.replace('__DATA__',data)
open(out,'w',encoding='utf8').write(html);print('preview built:',len(names),'pages ->',out)
