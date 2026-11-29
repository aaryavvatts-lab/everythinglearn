#!/usr/bin/env python3
"""Build a single-file interactive study page from a study kit folder. Standard library only.

  build_study_page.py learn/<topic>/ [--out study.html] [--title "..."] [--check]

Reads lesson.md (required) and quiz.json, cards.json, exam.json (optional) from the folder and writes
study.html: lesson, flashcards with spaced boxes, quiz with feedback, timed exam mode, progress.
The page is self-contained: no network requests, works offline, progress is saved in the browser
(localStorage, falling back to memory in sandboxes that block it), prints cleanly and is keyboard usable.
--check only validates: the data parses, required parts exist and the page makes no external requests.
Math written as $...$ is shown as plain text (no external renderer is loaded).
"""
import argparse
import html
import json
import os
import re
import sys


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"(?<![\w])_([^_\n]+)_(?![\w])", r"<em>\1</em>", s)

    def link(m):
        url = m.group(2).replace("&amp;", "&")
        if re.match(r"^(https?://|#|[\w./-]+$)", url):
            return '<a href="%s" rel="noopener noreferrer">%s</a>' % (html.escape(url, quote=True), m.group(1))
        return m.group(1)

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)


def md_to_html(md):
    out, lines, i = [], md.split("\n"), 0
    para, stack = [], []

    def flush_para():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(x.strip() for x in para)))
            del para[:]

    def close_lists(to=0):
        while len(stack) > to:
            out.append("</%s>" % stack.pop())

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            flush_para(); close_lists()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            out.append("<pre><code>%s</code></pre>" % html.escape("\n".join(buf)))
        elif re.match(r"^#{1,6}\s", ln):
            flush_para(); close_lists()
            lvl = len(ln) - len(ln.lstrip("#"))
            txt = ln.lstrip("#").strip()
            slug = re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")
            out.append('<h%d id="%s">%s</h%d>' % (lvl, slug, inline(txt), lvl))
        elif re.match(r"^\s*([-*+])\s+", ln) or re.match(r"^\s*\d+[.)]\s+", ln):
            flush_para()
            kind = "ol" if re.match(r"^\s*\d+[.)]\s+", ln) else "ul"
            if not stack or stack[-1] != kind:
                close_lists()
                out.append("<%s>" % kind); stack.append(kind)
            out.append("<li>%s</li>" % inline(re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", ln)))
        elif ln.strip().startswith("|"):
            flush_para(); close_lists()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i]); i += 1
            i -= 1
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            body = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r if c)]
            t = ["<div class=\"tw\"><table>"]
            for n, r in enumerate(body):
                tag = "th" if n == 0 else "td"
                t.append("<tr>" + "".join("<%s>%s</%s>" % (tag, inline(c), tag) for c in r) + "</tr>")
            t.append("</table></div>")
            out.append("".join(t))
        elif ln.strip().startswith(">"):
            flush_para(); close_lists()
            out.append("<blockquote>%s</blockquote>" % inline(ln.strip().lstrip(">").strip()))
        elif not ln.strip():
            flush_para(); close_lists()
        else:
            close_lists()
            para.append(ln)
        i += 1
    flush_para(); close_lists()
    return "\n".join(out)


PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#fbfaf7;--fg:#1d2330;--mut:#5b6475;--card:#fff;--line:#dcd8cf;--acc:#2f5fd0;--ok:#1d7a46;--bad:#b3261e;--warn:#9a6a00}
@media(prefers-color-scheme:dark){:root{--bg:#14171d;--fg:#e8eaf0;--mut:#9aa3b5;--card:#1c212b;--line:#2c3340;--acc:#7da2ff;--ok:#5fcf8f;--bad:#ff8a80;--warn:#e0b341}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
header{padding:20px 20px 0;max-width:860px;margin:auto}h1{margin:0 0 4px;font-size:1.6rem}.sub{color:var(--mut);font-size:.9rem}
nav{display:flex;gap:6px;flex-wrap:wrap;padding:14px 20px;max-width:860px;margin:auto;position:sticky;top:0;background:var(--bg);z-index:5}
nav button{font:inherit;padding:8px 14px;border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:999px;cursor:pointer}
nav button[aria-selected=true]{background:var(--acc);color:#fff;border-color:var(--acc)}
main{max-width:860px;margin:auto;padding:0 20px 60px}section[hidden]{display:none}
button.b{font:inherit;padding:9px 16px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
button.p{background:var(--acc);color:#fff;border-color:var(--acc)}button:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:14px 0}
.fc{min-height:180px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:1.25rem;cursor:pointer;user-select:none}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}.mut{color:var(--mut);font-size:.9rem}
.opt{display:block;padding:9px 12px;margin:6px 0;border:1px solid var(--line);border-radius:10px;cursor:pointer}.opt input{margin-right:8px}
.ok{color:var(--ok)}.bad{color:var(--bad)}.warn{color:var(--warn)}.fb{margin-top:10px;padding:10px 12px;border-left:4px solid var(--line);background:rgba(127,127,127,.08);border-radius:6px}
input[type=text],input[type=number],textarea{width:100%;font:inherit;padding:9px;border-radius:8px;border:1px solid var(--line);background:var(--bg);color:var(--fg)}
table{border-collapse:collapse;width:100%}th,td{border:1px solid var(--line);padding:6px 9px;text-align:left}.tw{overflow-x:auto}
pre{background:rgba(127,127,127,.12);padding:12px;border-radius:8px;overflow-x:auto}code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.92em}
blockquote{margin:12px 0;padding:4px 14px;border-left:4px solid var(--acc);color:var(--mut)}
.bar{height:10px;background:var(--line);border-radius:6px;overflow:hidden}.bar i{display:block;height:100%;background:var(--acc)}
.lab{display:inline-block;padding:2px 10px;border-radius:999px;font-size:.85rem;border:1px solid var(--line)}
@media print{nav,.noprint,[data-tab]:not([data-tab=lesson]){display:none!important}body{background:#fff;color:#000}[data-tab=lesson]{display:block!important}}
</style></head><body>
<header><h1 id="ttl"></h1><div class="sub" id="sub"></div></header>
<nav role="tablist" id="nav"></nav>
<main>
<section data-tab="lesson" id="t-lesson"></section>
<section data-tab="cards" id="t-cards" hidden></section>
<section data-tab="quiz" id="t-quiz" hidden></section>
<section data-tab="exam" id="t-exam" hidden></section>
<section data-tab="progress" id="t-progress" hidden></section>
</main>
<script id="kit" type="application/json">__DATA__</script>
<script>
(function(){
"use strict";
var K=JSON.parse(document.getElementById('kit').textContent);
var mem={};var store={get:function(k){try{var v=localStorage.getItem(k);return v===null?(mem[k]||null):v}catch(e){return mem[k]||null}},set:function(k,v){mem[k]=v;try{localStorage.setItem(k,v)}catch(e){}}};
var KEY='everythinglearn:'+K.title;
function load(){try{return JSON.parse(store.get(KEY))||{}}catch(e){return{}}}
function save(s){store.set(KEY,JSON.stringify(s))}
var S=load();S.sessions=S.sessions||[];S.cards=S.cards||{};
function today(){return new Date().toISOString().slice(0,10)}
function el(t,a,h){var e=document.createElement(t);if(a)for(var k in a)e.setAttribute(k,a[k]);if(h!==undefined)e.innerHTML=h;return e}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
document.getElementById('ttl').textContent=K.title;
document.getElementById('sub').textContent=(K.level?K.level+' · ':'')+'works offline · progress saved in this browser';
var tabs=[['lesson','Lesson']];if(K.cards&&K.cards.length)tabs.push(['cards','Flashcards']);if(K.quiz)tabs.push(['quiz','Quiz']);if(K.exam)tabs.push(['exam','Exam']);tabs.push(['progress','Progress']);
var nav=document.getElementById('nav');
function show(id){tabs.forEach(function(t){document.getElementById('t-'+t[0]).hidden=t[0]!==id});[].forEach.call(nav.children,function(b){b.setAttribute('aria-selected',b.dataset.id===id)});if(id==='progress')renderProgress()}
tabs.forEach(function(t){var b=el('button',{role:'tab','data-id':t[0]},t[1]);b.onclick=function(){show(t[0])};nav.appendChild(b)});
document.getElementById('t-lesson').innerHTML=K.lesson_html;
/* flashcards */
var q=[],cur=null,flipped=false;
function dueCards(){var t=today();return K.cards.filter(function(c){var s=S.cards[c.id];return !s||s.due<=t})}
function cardFront(c){return c.cloze||/\{\{c\d+::/.test(c.front)?esc(c.front).replace(/\{\{c\d+::(.*?)(::.*?)?\}\}/g,'<strong>[ … ]</strong>'):esc(c.front)}
function cardBack(c){if(/\{\{c\d+::/.test(c.front))return esc(c.front).replace(/\{\{c\d+::(.*?)(::.*?)?\}\}/g,'<strong class="ok">$1</strong>');return esc(c.back)}
function grade(c,qv){var s=S.cards[c.id]||{ease:2.5,interval:0,reps:0};if(qv<3){s.reps=0;s.interval=1}else{s.reps++;s.interval=s.reps===1?1:s.reps===2?6:Math.max(1,Math.round(s.interval*s.ease))}
s.ease=Math.max(1.3,+(s.ease+0.1-(5-qv)*(0.08+(5-qv)*0.02)).toFixed(3));var d=new Date();d.setDate(d.getDate()+s.interval);s.due=d.toISOString().slice(0,10);S.cards[c.id]=s;save(S)}
function renderCards(){var root=document.getElementById('t-cards');root.innerHTML='';if(!q.length)q=dueCards().slice();
var all=K.cards.length,due=dueCards().length;root.appendChild(el('p',{class:'mut'},due+' due of '+all+' cards. Try to recall the answer before you flip.'));
if(!q.length){root.appendChild(el('div',{class:'card'},'<strong class="ok">All caught up.</strong> Come back when more cards are due.'));return}
cur=q[0];flipped=false;var c=el('div',{class:'card fc',tabindex:'0',role:'button','aria-label':'Flip card'},cardFront(cur));
function flip(){flipped=!flipped;c.innerHTML=flipped?cardBack(cur):cardFront(cur);btns.hidden=!flipped}
c.onclick=flip;c.onkeydown=function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();flip()}};root.appendChild(c);
var btns=el('div',{class:'row'});btns.hidden=true;[['Again',1],['Hard',3],['Good',4],['Easy',5]].forEach(function(p){var b=el('button',{class:'b'},p[0]);b.onclick=function(){grade(cur,p[1]);if(p[1]<3)q.push(q.shift());else q.shift();renderCards()};btns.appendChild(b)});root.appendChild(btns);
root.appendChild(el('p',{class:'mut noprint'},'Space flips the card. Cards you miss come back today.'))}
/* quiz engine */
function norm(s){return String(s).toLowerCase().replace(/[^\w\s.\-]/g,' ').replace(/\b(a|an|the)\b/g,' ').replace(/\s+/g,' ').trim()}
function itemUI(it,n,answers,immediate,done){
var box=el('div',{class:'card'});box.appendChild(el('div',{class:'mut'},'Question '+n+' · '+it.objective));box.appendChild(el('p',{},'<strong>'+esc(it.prompt)+'</strong>'));
var get;
if(it.type==='mcq'||it.type==='multi'||it.type==='tf'){var opts=it.type==='tf'?['True','False']:it.options;var name='q'+it.id+Math.random();
opts.forEach(function(o,i){var l=el('label',{class:'opt'});var inp=el('input',{type:it.type==='multi'?'checkbox':'radio',name:name,value:i});l.appendChild(inp);l.appendChild(document.createTextNode(o));box.appendChild(l)});
get=function(){var v=[].slice.call(box.querySelectorAll('input:checked')).map(function(x){return +x.value});if(!v.length)return null;if(it.type==='multi')return v;if(it.type==='tf')return v[0]===0;return v[0]}}
else if(it.type==='numeric'){var ni=el('input',{type:'number',step:'any','aria-label':'answer'});box.appendChild(ni);get=function(){return ni.value===''?null:parseFloat(ni.value)}}
else if(it.type==='short'){var si=el('input',{type:'text','aria-label':'answer'});box.appendChild(si);get=function(){return si.value.trim()||null}}
else{var ta=el('textarea',{rows:'4','aria-label':'answer'});box.appendChild(ta);get=function(){return ta.value.trim()||null}}
var fb=el('div',{'aria-live':'polite'});box.appendChild(fb);var credit=null;
function score(v){if(v===null)return 0;if(it.type==='mcq')return v===it.answer?1:0;if(it.type==='tf')return v===it.answer?1:0;
if(it.type==='multi')return JSON.stringify(v.slice().sort())===JSON.stringify(it.answer.slice().sort())?1:0;
if(it.type==='numeric')return Math.abs(v-it.answer)<=(it.tolerance||0)+1e-12?1:0;
if(it.type==='short'){var pool=[it.answer].concat(it.accept||[]).map(norm);return pool.indexOf(norm(v))>=0?1:0}return null}
function reveal(){var v=get();var sc=score(v);var html='';
if(it.type==='explain'){html='<div class="fb"><strong>Self-check:</strong> tick each point your answer covered.</div>';var w=el('div',{});(it.rubric||[]).forEach(function(r,i){w.appendChild(el('label',{class:'opt'},'<input type="checkbox" data-r="'+i+'"> '+esc(r)))});fb.innerHTML=html;fb.appendChild(w);
var fin=el('button',{class:'b p'},'Done');fin.onclick=function(){var n=w.querySelectorAll('input:checked').length;credit=(it.rubric.length?n/it.rubric.length:0);fb.appendChild(el('div',{class:'fb'},(it.answer?'<strong>Model answer:</strong> '+esc(String(it.answer))+'<br>':'')+esc(it.explanation||'')));fin.disabled=true;done(credit)};fb.appendChild(fin);return}
credit=sc;var good=sc===1;if(it.type==='short'&&sc===0&&v!==null){html='<div class="fb warn"><strong>Not an exact match.</strong> Compare with the expected answer: '+esc(String(it.answer))+'. Count it right only if you meant the same thing.</div>';
fb.innerHTML=html;fb.appendChild(el('div',{class:'fb'},esc(it.explanation||'')));if(immediate){var yes=el('button',{class:'b'},'I meant the same');yes.onclick=function(){credit=1;yes.disabled=true;done(1)};fb.appendChild(yes)}done(0,true);return}
html='<div class="fb '+(good?'ok':'bad')+'"><strong>'+(v===null?'No answer.':good?'Correct.':'Not quite.')+'</strong> '+esc(it.explanation||'')+'</div>';fb.innerHTML=html;done(sc)}
box.reveal=reveal;box.getCredit=function(){return credit};box.getValue=get;
if(immediate){var b=el('button',{class:'b p'},'Check');b.onclick=function(){b.disabled=true;[].forEach.call(box.querySelectorAll('input,textarea'),function(x){x.disabled=true});reveal()};box.appendChild(b)}
return box}
function labelOf(p){return p<50?'Gap':p<80?'Shaky':p<90?'Solid':'Strong'}
function runQuiz(root,data,opts){root.innerHTML='';var items=data.items;var res={};var boxes=[];var left=items.length;var timer=null;
var head=el('div',{class:'card'});root.appendChild(head);
if(opts.timed&&data.time_limit_minutes){var end=Date.now()+data.time_limit_minutes*60000;var tv=el('strong',{});head.appendChild(document.createTextNode('Time left: '));head.appendChild(tv);
timer=setInterval(function(){var s=Math.max(0,Math.round((end-Date.now())/1000));tv.textContent=Math.floor(s/60)+':'+('0'+s%60).slice(-2);if(s===0){clearInterval(timer);finish(true)}},500)}
else head.innerHTML='<span class="mut">'+(opts.timed?'Exam mode: answers are checked at the end.':'Answer each question, press Check, and read the explanation. No hints here: this is a test of what you can retrieve.')+'</span>';
items.forEach(function(it,i){var b=itemUI(it,i+1,res,!opts.timed,function(c,pending){if(!pending){res[it.id]=c;left--;}});boxes.push(b);root.appendChild(b)});
var fin=el('button',{class:'b p'},opts.timed?'Submit exam':'Finish and see results');var out=el('div',{});root.appendChild(el('div',{class:'row'})).appendChild(fin);root.appendChild(out);
function finish(force){if(timer)clearInterval(timer);boxes.forEach(function(b,i){var it=items[i];if(it.type==='explain'){if(res[it.id]===undefined)res[it.id]=null;return}
if(res[it.id]===undefined){[].forEach.call(b.querySelectorAll('input,textarea'),function(x){x.disabled=true});if(opts.timed)b.reveal();if(res[it.id]===undefined)res[it.id]=(b.getCredit()===null?0:b.getCredit())}else if(b.getCredit()!==null)res[it.id]=b.getCredit()});
var byObj={};data.objectives.forEach(function(o){byObj[o.id]={e:0,p:0,t:o.text}});items.forEach(function(it){var o=byObj[it.objective];if(o&&res[it.id]!==null){o.p++;o.e+=(res[it.id]||0)}});
var html='<div class="card"><h3>Results</h3>';var tot=0,totp=0;Object.keys(byObj).forEach(function(k){var o=byObj[k];var pc=o.p?Math.round(1000*o.e/o.p)/10:null;if(o.p){tot+=o.e;totp+=o.p}
var lab=pc===null?'Not assessed':labelOf(pc);var prior=S.sessions.some(function(s){return s.date<today()&&s.objectives[k]&&s.objectives[k].pct>=90});if(lab==='Strong'&&prior)lab='Mastered';o.lab=lab;o.pc=pc;
html+='<p><span class="lab">'+lab+'</span> <strong>'+k+'</strong> '+(pc===null?'':pc+'%')+' <span class="mut">'+esc(o.t)+'</span></p>'});
var skipped=items.filter(function(it){return res[it.id]===null}).length;var overall=totp?Math.round(1000*tot/totp)/10:0;html+='<p><strong>Overall '+overall+'%</strong>'+(skipped?' <span class="mut">('+skipped+' open answer(s) not scored: compare them with the rubric yourself)</span>':'')+'</p><p class="mut">Gap and Shaky topics need re-teaching, not just re-reading. Strong becomes Mastered only if you pass again on a later day. Aim to retake this in 1 to 3 days.</p></div>';
out.innerHTML=html;var so={};Object.keys(byObj).forEach(function(k){so[k]={pct:byObj[k].pc,label:byObj[k].lab}});S.sessions.push({date:today(),quiz:data.title||'',objectives:so,overall:overall});save(S);fin.disabled=true}
fin.onclick=function(){finish(false)}}
function renderQuiz(){runQuiz(document.getElementById('t-quiz'),K.quiz,{timed:false})}
function renderExam(){var r=document.getElementById('t-exam');r.innerHTML='';var go=el('button',{class:'b p'},'Start exam'+(K.exam.time_limit_minutes?' ('+K.exam.time_limit_minutes+' min)':''));var c=el('div',{class:'card'},'<p>Exam conditions: no notes, no hints, answers are checked only when you submit.</p>');c.appendChild(go);r.appendChild(c);go.onclick=function(){runQuiz(r,K.exam,{timed:true})}}
function renderProgress(){var r=document.getElementById('t-progress');r.innerHTML='';var last={};S.sessions.forEach(function(s){for(var k in s.objectives)last[k]=s.objectives[k]});
var h='<div class="card"><h3>Objectives</h3>';var ids=(K.quiz?K.quiz.objectives:[]);if(!ids.length)h+='<p class="mut">No quiz in this kit.</p>';ids.forEach(function(o){var l=last[o.id];h+='<p><span class="lab">'+(l?l.label:'Not assessed')+'</span> <strong>'+o.id+'</strong> <span class="mut">'+esc(o.text)+'</span></p>'});h+='</div>';
var due=K.cards?dueCards().length:0;h+='<div class="card"><h3>Flashcards</h3><p>'+(K.cards?K.cards.length:0)+' cards, '+due+' due today.</p></div>';
h+='<div class="card"><h3>Sessions</h3>'+(S.sessions.length?S.sessions.slice().reverse().map(function(s){return '<p>'+esc(s.date)+' · '+esc(s.quiz)+' · '+s.overall+'%</p>'}).join(''):'<p class="mut">No quiz taken yet.</p>')+'</div>';
r.innerHTML=h;var rb=el('button',{class:'b noprint'},'Reset my progress on this device');rb.onclick=function(){if(confirm('Delete saved progress for this kit?')){S={sessions:[],cards:{}};save(S);renderProgress()}};r.appendChild(rb)}
if(K.cards&&K.cards.length)renderCards();if(K.quiz)renderQuiz();if(K.exam)renderExam();show('lesson');
})();
</script></body></html>
"""


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def build(folder, title=None):
    lp = os.path.join(folder, "lesson.md")
    if not os.path.isfile(lp):
        raise SystemExit("lesson.md not found in " + folder)
    lesson = open(lp, encoding="utf-8").read()
    m = re.search(r"^#\s+(.+)$", lesson, re.M)
    kit = {"title": title or (m.group(1).strip() if m else "Study kit")}
    lv = re.search(r"^Level:\s*(.+)$", lesson, re.M)
    kit["level"] = lv.group(1).strip() if lv else ""
    kit["lesson_html"] = md_to_html(re.sub(r"^#\s+.+\n", "", lesson, count=1, flags=re.M))
    for key, fn in (("quiz", "quiz.json"), ("exam", "exam.json")):
        p = os.path.join(folder, fn)
        if os.path.isfile(p):
            kit[key] = load_json(p)
    p = os.path.join(folder, "cards.json")
    if os.path.isfile(p):
        kit["cards"] = load_json(p).get("cards", [])
    return kit


def render(kit):
    data = json.dumps(kit, ensure_ascii=False).replace("</", "<\\/")
    return PAGE.replace("__TITLE__", html.escape(kit["title"])).replace("__DATA__", data)


def check(page):
    problems = []
    m = re.search(r'<script id="kit" type="application/json">(.*?)</script>', page, re.S)
    if not m:
        problems.append("embedded data block missing")
    else:
        try:
            kit = json.loads(m.group(1).replace("<\\/", "</"))
            if not kit.get("lesson_html"):
                problems.append("lesson is empty")
        except ValueError as exc:
            problems.append("embedded data is not valid JSON: %s" % exc)
    body = re.sub(r'<script id="kit".*?</script>', "", page, flags=re.S)
    body = re.sub(r"<div class=\"tw\">.*?</div>", "", body, flags=re.S)
    for pat, what in ((r'<script[^>]+src=', "external script"), (r'<link[^>]+href=', "external stylesheet"), (r"@import", "css import"), (r"url\(\s*['\"]?https?:", "external css url"), (r"<img[^>]+src=[\"']?https?:", "external image"), (r"\b(fetch|XMLHttpRequest|WebSocket|sendBeacon)\s*\(", "network call")):
        if re.search(pat, body):
            problems.append("makes an external request: " + what)
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--out")
    ap.add_argument("--title")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    try:
        kit = build(a.folder, a.title)
    except (OSError, ValueError) as exc:
        print("FAIL " + str(exc))
        return 1
    page = render(kit)
    problems = check(page)
    if problems:
        for p in problems:
            print("FAIL " + p)
        return 1
    if a.check:
        print("study page check: PASS (%d cards, quiz %s, exam %s, %d KB)" % (len(kit.get("cards", [])), "yes" if "quiz" in kit else "no", "yes" if "exam" in kit else "no", len(page) // 1024))
        return 0
    out = a.out or os.path.join(a.folder, "study.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("wrote %s (%d KB)" % (out, len(page) // 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main())
