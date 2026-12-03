# Injects tools/assistant.js into index.html between <!--ASK-->...<!--/ASK--> markers. Run from markase-site/: python3 tools/build_assistant.py
import os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
js=open(R+'/tools/assistant.js',encoding='utf8').read().replace('</script','<\\/script')
f=R+'/index.html';s=open(f,encoding='utf8').read()
blk='<!--ASK--><script>'+js+'</script><!--/ASK-->'
if '<!--ASK-->' in s:s=re.sub(r'<!--ASK-->.*?<!--/ASK-->',lambda m:blk,s,flags=re.S)
else:
    i=s.index("<script>addEventListener('DOMContentLoaded',function(){var b=document.getElementById('ask')");j=s.index('</script>',i)+9;s=s[:i]+blk+s[j:]
open(f,'w',encoding='utf8').write(s);print('assistant injected',len(js),'bytes')
