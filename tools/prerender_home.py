"""Render the existing validated download UI into staged homepage HTML.

Use the same runtime rules, not a second release catalogue. Only loopback is
allowed in the rendering browser. The final package hashes the rendered HTML.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import re,threading
from playwright.sync_api import sync_playwright
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
def build(root):
    pagefile=root/'index.html';source=pagefile.read_text(encoding='utf-8')
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(root)))
    base=f'http://127.0.0.1:{server.server_port}/'
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            context=browser.new_context(locale='en-US',color_scheme='dark',service_workers='block')
            context.route('**/*',lambda route:route.continue_() if route.request.url.startswith(base) else route.abort())
            page=context.new_page();errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(base,wait_until='domcontentloaded')
            page.wait_for_function("document.querySelectorAll('#gs-download-grid .download-product').length===9")
            result=page.evaluate("""(base)=>{
                function safeHTML(node){const clone=node.cloneNode(true);
                    for(const a of clone.querySelectorAll('a[href]')){
                        if(a.href.startsWith(base))a.setAttribute('href',a.href.slice(base.length));
                    }
                    return clone.outerHTML;
                }
                const panels=Object.fromEntries([...document.querySelectorAll('.appcard')].map(card=>[card.dataset.app,safeHTML(card.querySelector('.gs-platform-downloads'))]));
                const grid=document.querySelector('#gs-download-grid');
                grid.setAttribute('data-prebuilt','true');
                return {panels,grid:safeHTML(grid)};
            }""",base)
            # Pre-render only stable, documented search results and breadcrumb on both routes.
            explorer_pages={}
            for route,relative in [('features/','../'),('features.html','')]:
                page.goto(base+route,wait_until='domcontentloaded')
                page.wait_for_function("document.querySelectorAll('.explorer-result').length===109")
                explorer_pages[route]=page.evaluate("""({base,relative})=>{
                    function copy(node){
                        const clone=node.cloneNode(true);
                        for(const a of clone.querySelectorAll('a[href]')){
                            if(a.href.startsWith(base))a.setAttribute('href',relative+a.href.slice(base.length));
                        }
                        return clone.outerHTML;
                    }
                    const results=document.querySelector('#feature-results');
                    results.dataset.prebuilt='true';
                    return {results:copy(results),breadcrumb:copy(document.querySelector('.site-breadcrumb'))};
                }""",{'base':base,'relative':relative})
            assert not errors,errors
            context.close();browser.close()
        assert len(result['panels'])==9
        pattern=r'<article class="appcard"[^>]*data-app="([^"]+)"[^>]*>[\s\S]*?</article>'
        def inject(m):
            panel=result['panels'][m[1]]
            assert m[0].endswith('</div></article>') and '<section' in panel
            return m[0][:-len('</div></article>')]+panel+'</div></article>'
        html,n=re.subn(pattern,inject,source);assert n==9,n
        marker='<div id="gs-download-grid" class="download-grid"></div>'
        assert html.count(marker)==1
        html=html.replace(marker,result['grid'])
        assert base not in html
        pagefile.write_text(html,encoding='utf-8')
        for route,content in explorer_pages.items():
            dest=root/('features/index.html' if route=='features/' else 'features.html')
            source=dest.read_text(encoding='utf-8')
            placeholder='<div id="feature-results" class="explorer-results"></div>'
            assert source.count(placeholder)==1
            source=source.replace(placeholder,content['results'])
            source=source.replace('<main id="main"',content['breadcrumb']+'<main id="main"',1)
            assert base not in source
            dest.write_text(source,encoding='utf-8')
        print('PASS: 109 pre-rendered feature results and breadcrumb on both explorer routes')
        print('PASS: pre-rendered nine application download panels and nine Download Center cards from existing validated runtime')
    finally:
        server.shutdown();server.server_close();thread.join(timeout=5)
