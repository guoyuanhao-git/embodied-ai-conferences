"""Bounded, allowlisted official fetches. No browser/model credentials."""
import hashlib, ipaddress, socket, ssl
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, HTTPSHandler, ProxyHandler, Request

class TextPage(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style','noscript'): self.skip+=1
    def handle_endtag(self,tag):
        if tag in ('script','style','noscript'): self.skip=max(0,self.skip-1)
        if tag in ('p','div','tr','li','h1','h2','h3','td'): self.parts.append(' ')
    def handle_data(self,data):
        if not self.skip:self.parts.append(data)

def allowed(url,domains):
    try:
        u=urlsplit(url)
        return u.scheme=='https' and u.port in (None,443) and not u.username and not u.password and any(u.hostname==d or u.hostname.endswith('.'+d) for d in domains)
    except (TypeError,ValueError,AttributeError): return False

def fetch(url,domains,*,max_bytes=3*1024*1024):
    def check(target):
        if not allowed(target,domains):raise ValueError('URL outside official allowlist')
        for item in socket.getaddrinfo(urlsplit(target).hostname,443,type=socket.SOCK_STREAM):
            if not ipaddress.ip_address(item[4][0]).is_global:raise ValueError('Non-public destination')
    class Redirect(HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,newurl):
            check(newurl)
            return super().redirect_request(req,fp,code,msg,headers,newurl)
    check(url)
    context=ssl.create_default_context()
    if Path("/etc/ssl/cert.pem").exists():context.load_verify_locations("/etc/ssl/cert.pem")
    with build_opener(ProxyHandler({}),HTTPSHandler(context=context),Redirect()).open(Request(url,headers={'User-Agent':'EmbodiedConferences/0.1 (official-source verification)'}),timeout=25) as response:
        check(response.url)
        raw=response.read(max_bytes+1)
        if len(raw)>max_bytes:raise ValueError('Source exceeds size budget')
        if 'html' not in response.headers.get('Content-Type',''):raise ValueError('Expected HTML')
        html=raw.decode(response.headers.get_content_charset() or 'utf-8',errors='replace')
        parser=TextPage();parser.feed(html)
        return {'url':response.url,'text':' '.join(' '.join(parser.parts).split()),'sha256':hashlib.sha256(raw).hexdigest(),'html':html}
