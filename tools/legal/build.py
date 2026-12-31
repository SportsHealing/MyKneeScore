"""Builds terms.html and privacy.html from the Markdown in tools/legal/.

The wording is legal text. Change the .md files only with sign off from the
lawyer, then run from the repo root:  python3 tools/legal/build.py
Placeholders in [CAPITALS] show highlighted on the page until they are filled.
"""
import re, html, sys
SRC="tools/legal/"
shell=open("track-progress.html").read()
head_end=shell.index("<main id=\"top\">"); main_end=shell.index("</main>")+len("</main>")
top=shell[:head_end]; bottom=shell[main_end:]
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",t)
    t=re.sub(r"`(.+?)`",r"<code>\1</code>",t)
    t=re.sub(r"\[([^\]]+)\]\((https?://[^)]+|[a-z-]+\.html|mailto:[^)]+)\)",r'<a href="\2">\1</a>',t)
    t=re.sub(r'(?<![">])(https?://[^\s<)]+[^\s<).,])',r'<a href="\1">\1</a>',t)
    # placeholders stand out so nobody publishes one by mistake
    t=re.sub(r"(\[[A-Z][A-Z0-9 ,.:'()/-]{2,}\])",r'<mark class="todo">\1</mark>',t)
    return t
def md(text):
    text=re.sub(r"<!--.*?-->\s*","",text,flags=re.S)  # team notes stay out of the public page
    out=[]; lines=text.split("\n"); i=0; inlist=False; title=None
    def close():
        nonlocal inlist
        if inlist: out.append("</ul>"); inlist=False
    while i<len(lines):
        l=lines[i].rstrip()
        if l.startswith("# "): title=l[2:]; i+=1; continue
        if l.startswith("## "):
            close(); t=l[3:]; sid=re.sub(r"[^a-z0-9]+","-",t.lower()).strip("-")
            out.append(f'<h2 id="{sid}">{inline(t)}</h2>')
        elif l.startswith("### "): close(); out.append(f"<h3>{inline(l[4:])}</h3>")
        elif l.startswith("|"):
            close(); rows=[]
            while i<len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i+=1
            rows=[r for r in rows if not all(re.fullmatch(r":?-+:?",c) for c in r)]
            out.append('<div class="table-scroll"><table><thead><tr>'+"".join(f"<th>{inline(c)}</th>" for c in rows[0])+"</tr></thead><tbody>"+
                "".join("<tr>"+"".join(f"<td>{inline(c)}</td>" for c in r)+"</tr>" for r in rows[1:])+"</tbody></table></div>")
            continue
        elif re.match(r"^\s*- ",l):
            if not inlist: out.append("<ul>"); inlist=True
            out.append(f"<li>{inline(re.sub(r'^\s*- ','',l))}</li>")
        elif l.startswith(">"): close(); out.append(f"<blockquote>{inline(l.lstrip('> '))}</blockquote>")
        elif l.strip()=="" or l.strip()=="---": close()
        else:
            close(); para=[l]
            while i+1<len(lines) and lines[i+1].strip() and not re.match(r"^(#|\||\s*- |>)",lines[i+1]): i+=1; para.append(lines[i].rstrip())
            body="<br>".join(inline(x) for x in para)
            m=re.match(r"^(\d+\.\d+)\s",para[0])
            out.append(f'<p class="clause" id="c{m.group(1)}">{body}</p>' if m else f"<p>{body}</p>")
        i+=1
    close(); return title,"\n      ".join(out)
CSS="""
  /* ---------- Legal pages: additions only ---------- */
  .legal { padding: clamp(2.4rem, 6vw, 4rem) 0 clamp(3rem, 7vw, 5rem); }
  .legal .wrap { max-width: 46em; }
  .legal h2 { font-size: clamp(1.6rem, 3.4vw, 2.1rem); margin: 2.6rem 0 0.8rem; scroll-margin-top: 90px; }
  .legal h3 { font-family: var(--body); font-size: 1.05rem; font-weight: 700; color: var(--green-ink); margin: 1.4rem 0 0.4rem; }
  .legal p, .legal li { font-size: 1.05rem; line-height: 1.65; }
  .legal p { margin: 0 0 0.8rem; }
  .legal ul { margin: 0 0 1rem; padding-left: 1.3rem; }
  .legal li { margin-bottom: 0.35rem; }
  .legal a { color: var(--green-ink); overflow-wrap: anywhere; }
  .legal p, .legal li { overflow-wrap: break-word; }
  .legal .table-scroll { overflow-x: auto; margin: 0 0 1.2rem; }
  .legal table { border-collapse: collapse; width: 100%; min-width: 30em; font-size: 0.98rem; }
  .legal th, .legal td { text-align: left; vertical-align: top; padding: 0.6rem 0.8rem; border-bottom: 1px solid var(--line); }
  .legal th { font-weight: 700; color: var(--green-ink); border-bottom: 2px solid var(--green-ink); }
  .legal mark.todo { background: var(--gold-pale); color: var(--green-deep); padding: 0 0.2em; border-radius: 3px; }
"""
for src,out,title,desc in [("terms-of-service.md","terms.html","Terms of service","The rules for using mykneescore.com: what the knee scores are, what they are not, and our responsibility to you."),
                           ("privacy-policy.md","privacy.html","Privacy policy","What happens to your information on mykneescore.com. Your answers and your score stay on your device.")]:
    t,body=md(open(SRC+src).read())
    page=top
    page=re.sub(r"<title>.*?</title>",f"<title>{title} | My Knee Score</title>",page)
    page=re.sub(r'(<meta name="description" content=")[^"]*',r"\g<1>"+desc,page)
    page=re.sub(r'(<meta property="og:description" content=")[^"]*',r"\g<1>"+desc,page)
    page=re.sub(r'(<meta property="og:title" content=")[^"]*',r"\g<1>"+title+" | My Knee Score",page)
    page=page.replace("https://mykneescore.com/track-progress.html","https://mykneescore.com/"+out)
    page=page.replace(' aria-current="page"',"")
    i=page.rindex("</style>"); page=page[:i]+CSS.lstrip("\n")+page[i:]
    main=f'''<main id="top">
  <section class="a-hero">
    <div class="wrap">
      <h1>{title}</h1>
    </div>
  </section>
  <section class="legal">
    <div class="wrap">
      {body}
    </div>
  </section>
</main>'''
    b=re.sub(r'Page updated [0-9]+ [A-Za-z]+ 2026',"Page updated 30 December 2026",bottom)
    if 'privacy.html">Privacy policy' not in b:  # the shell page's footer normally has it
        k=b.index('    <p class="foot-find">Find me:'); k=b.index("\n",k)+1
        b=b[:k]+'    <p class="foot-find"><a href="terms.html">Terms of service</a> &middot; <a href="privacy.html">Privacy policy</a></p>\n'+b[k:]
    open(out,"w").write(page+main+b)
    print(out, len(page+main+b), "placeholders:", (page+main+b).count('class="todo"'))
