import json,sys,re,webbrowser
PROJECT_URL="https://github.com/Ayens0/bmw-mini-code-reader"
from pathlib import Path
from collections import defaultdict
ROOT=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parent))
DATA=json.loads((ROOT/'library.json').read_text(encoding='utf-8'))
GROUPS=defaultdict(list)
for r in DATA:GROUPS[r['code']].append(r)
def find(query,lang):
 q=query.strip().upper();q=q[1:4] if re.fullmatch('[A-Z][A-Z0-9]{3}[AZ]',q) else q
 codes=[q] if q in GROUPS else [c for c,rs in GROUPS.items() if all(t in (' '.join([c]+[r[lang] for r in rs])).upper() for t in q.split())]
 codes.sort(key=lambda c:(0 if c==q else 1 if c.startswith(q) else 2,c))
 return [r for c in codes for r in GROUPS[c]]
if '--self-test' in sys.argv:
 assert len(GROUPS)==3736
 assert len(find('205','zh'))==len(GROUPS['205'])
 assert len(find('S205A','en'))==len(GROUPS['205'])
 assert len({r['code'] for r in find('6CP','en')})==1
 assert not any(r.get('translation')=='pending' for r in DATA)
 print('PASS: 3736 codes; all variants; full code normalization; both languages complete');sys.exit()
import tkinter as tk
from tkinter import ttk
EN='english' in Path(sys.executable if getattr(sys,'frozen',False) else sys.argv[0]).stem.lower() or '--english' in sys.argv
lang='en' if EN else 'zh'
T={
'zh':dict(title='VO-配置查询',sub='离线资料库 · 输入代码，直接查看全部不同解释',disclaimer='免责声明：本项目只提供查询和阅览服务。因使用本项目造成的设备损坏、数据丢失、保修损坏或其他损失，作者不承担任何责任。BMW、MINI 为各自权利人的商标，本项目与 BMW AG 无任何关联。',search='查找代码',clear='清空',hint='支持三位代码、完整 VO 代码和说明关键词，例如 205、S205A、巡航。',code='代码',desc='配置说明',source='资料标记',reference='参考资料',supplement='新增资料 · 待核对',machine='机器翻译 · 待核对',copy='复制所选',prev='上一页',next='下一页',copied='已复制',note='数据来源于公开网站收录的英文代码，经过翻译和校准，仍可能存在翻译偏差。同一代码的多种说明不代表均适用于同一车型。',empty='没有找到结果'),
'en':dict(title='VO-配置查询',sub='Offline library · Search a code to see every distinct interpretation',disclaimer='Disclaimer: This project provides lookup and reading services only. The author accepts no liability for equipment damage, data loss, warranty impairment or other losses arising from its use. BMW and MINI are trademarks of their respective owners. This project is not affiliated with BMW AG.',search='Search',clear='Clear',hint='Search a three-character code, full VO code or description, e.g. 205, S205A, cruise.',code='Code',desc='Configuration description',source='Data status',reference='Reference',supplement='Supplement · unverified',machine='Machine translated · unverified',copy='Copy selected',prev='Previous',next='Next',copied='Copied',note='Data was collected from public English code lists and translated and checked. Translation discrepancies may remain. Multiple interpretations of a code do not imply that all apply to the same vehicle.',empty='No results found')}
root=tk.Tk();root.geometry('1180x820');root.minsize(850,620);root.configure(bg='#f2f5fa')
style=ttk.Style();style.theme_use('clam');style.configure('Treeview',font=('Segoe UI',11),rowheight=42,background='white',fieldbackground='white',borderwidth=0);style.configure('Treeview.Heading',font=('Segoe UI',10,'bold'),background='#e9eef6',foreground='#53657d',padding=12);style.map('Treeview',background=[('selected','#dceaff')],foreground=[('selected','#14395f')]);style.configure('TButton',font=('Segoe UI',10),padding=(14,9));style.configure('Accent.TButton',background='#2167d5',foreground='white');style.map('Accent.TButton',background=[('active','#1556b8')])
warning=tk.Label(root,bg='#fff2d7',fg='#755328',font=('Segoe UI',10),justify='left',anchor='w',padx=24,pady=14);warning.pack(fill='x')
header=tk.Frame(root,bg='#13243e',padx=28,pady=22);header.pack(fill='x')
title=tk.Label(header,bg='#13243e',fg='white',font=('Segoe UI',24,'bold'),anchor='w');title.pack(fill='x')
subtitle=tk.Label(header,bg='#13243e',fg='#aebed5',font=('Segoe UI',11),anchor='w');subtitle.pack(fill='x',pady=(7,0))
body=tk.Frame(root,bg='#f2f5fa',padx=26,pady=20);body.pack(fill='both',expand=True)
bar=tk.Frame(body,bg='#f2f5fa');bar.pack(fill='x');query=tk.StringVar();entry=ttk.Entry(bar,textvariable=query,font=('Segoe UI',14));entry.pack(side='left',fill='x',expand=True,ipady=10)
search=ttk.Button(bar,style='Accent.TButton');search.pack(side='left',padx=(12,6));clear=ttk.Button(bar);clear.pack(side='left')
hint=tk.Label(body,bg='#f2f5fa',fg='#748399',font=('Segoe UI',10),anchor='w');hint.pack(fill='x',pady=(9,13))
summary=tk.Label(body,bg='#f2f5fa',fg='#24415f',font=('Segoe UI',11,'bold'),anchor='w');summary.pack(fill='x',pady=(0,10))
wrap=tk.Frame(body,bg='white');wrap.pack(fill='both',expand=True)
tree=ttk.Treeview(wrap,columns=('code','desc','source'),show='headings',selectmode='extended');tree.column('code',width=90,stretch=False);tree.column('desc',width=720);tree.column('source',width=210,stretch=False);scroll=ttk.Scrollbar(wrap,command=tree.yview);tree.configure(yscrollcommand=scroll.set);scroll.pack(side='right',fill='y');tree.pack(side='left',fill='both',expand=True)
# A read-only detail area lets long descriptions be read without clipping.
detail=tk.Text(body,height=3,font=('Segoe UI',11),bg='white',fg='#223c58',relief='flat',wrap='word',padx=12,pady=10);detail.pack(fill='x',pady=(10,0));detail.configure(state='disabled')
controls=tk.Frame(body,bg='#f2f5fa');controls.pack(fill='x',pady=(12,0));copy=ttk.Button(controls);copy.pack(side='left');nxt=ttk.Button(controls);nxt.pack(side='right');page_label=tk.Label(controls,bg='#f2f5fa',fg='#748399');page_label.pack(side='right',padx=16);prev=ttk.Button(controls);prev.pack(side='right')
footer=tk.Label(body,bg='#f2f5fa',fg='#748399',justify='left',anchor='w',font=('Segoe UI',9));footer.pack(fill='x',pady=(12,0))
results=[];page=0;PAGE=100;timer=None

def status(r):return T[lang]['reference']
def render():
 tree.delete(*tree.get_children());start=page*PAGE
 for i,r in enumerate(results[start:start+PAGE],start):tree.insert('', 'end',iid=str(i),values=(r['code'],r[lang],status(r)))
 count=len(set(r['code'] for r in results));summary.configure(text=(f'{count:,} 个代码 · {len(results):,} 条不同说明 · 总库 {len(GROUPS):,} 个代码' if lang=='zh' else f'{count:,} codes · {len(results):,} interpretations · {len(GROUPS):,} codes in library'))
 page_label.configure(text=f'{page+1} / {max(1,(len(results)+PAGE-1)//PAGE)}');prev.configure(state='normal' if page else 'disabled');nxt.configure(state='normal' if start+PAGE<len(results) else 'disabled');detail.configure(state='normal');detail.delete('1.0','end');detail.insert('end',T[lang]['empty'] if not results else '');detail.configure(state='disabled')
def run(*args):
 global results,page
 results=find(query.get(),lang);page=0;render()
def move(d):
 global page
 page+=d;render()
def show(*args):
 rs=[results[int(i)] for i in tree.selection()];detail.configure(state='normal');detail.delete('1.0','end');detail.insert('end','\n'.join(r['code']+'  '+r[lang]+'  ['+status(r)+']' for r in rs));detail.configure(state='disabled')
def copying():
 rs=[results[int(i)] for i in tree.selection()]
 if rs:root.clipboard_clear();root.clipboard_append('\n'.join(r['code']+' '+r[lang] for r in rs));summary.configure(text=T[lang]['copied'])
def debounce(*args):
 global timer
 if timer:root.after_cancel(timer)
 timer=root.after(180,run)
def layout(e=None):
 width=max(650,root.winfo_width()-56);warning.configure(wraplength=width);footer.configure(wraplength=width)
t=T[lang];root.title(t['title']);title.configure(text=t['title']);subtitle.configure(text=t['sub']);warning.configure(text=t['disclaimer']);hint.configure(text=t['hint']);footer.configure(text=t['note']);search.configure(text=t['search'],command=run);clear.configure(text=t['clear'],command=lambda:query.set(''));copy.configure(text=t['copy'],command=copying);prev.configure(text=t['prev'],command=lambda:move(-1));nxt.configure(text=t['next'],command=lambda:move(1))
for c in ('code','desc','source'):tree.heading(c,text=t[c])
query.trace_add('write',debounce);entry.bind('<Return>',run);tree.bind('<<TreeviewSelect>>',show);root.bind('<Configure>',layout);root.bind('<Escape>',lambda e:query.set(''));root.bind('<Control-f>',lambda e:entry.focus_set());language_choice=tk.StringVar(value='English' if lang=='en' else '简体中文')
language_picker=ttk.Combobox(controls,textvariable=language_choice,values=('简体中文','English'),state='readonly',width=14,font=('Segoe UI',10))
language_picker.pack(side='left',padx=14)
project_button=ttk.Button(controls,text='GitHub 项目' if lang=='zh' else 'GitHub project',command=lambda:webbrowser.open(PROJECT_URL))
project_button.pack(side='left')
def change_language(event=None):
 global lang
 lang='en' if language_choice.get()=='English' else 'zh'
 t=T[lang]
 project_button.configure(text='GitHub 项目' if lang=='zh' else 'GitHub project')
 root.title(t['title']);title.configure(text=t['title']);subtitle.configure(text=t['sub']);warning.configure(text=t['disclaimer']);hint.configure(text=t['hint']);footer.configure(text=t['note'])
 for widget,key in [(search,'search'),(clear,'clear'),(copy,'copy'),(prev,'prev'),(nxt,'next')]:widget.configure(text=t[key])
 for c in ('code','desc','source'):tree.heading(c,text=t[c])
 run();layout()
language_picker.bind('<<ComboboxSelected>>',change_language)
if '--ui-self-test' in sys.argv:
 root.withdraw();query.set('S205A');run();expected=len(results)
 assert root.title()=='VO-配置查询'
 assert PROJECT_URL=='https://github.com/Ayens0/bmw-mini-code-reader'
 assert all(status(r)==T[lang]['reference'] for r in DATA)
 language_choice.set('English');change_language()
 assert all(status(r)=='Reference' for r in DATA)
 assert lang=='en' and root.title()==T['en']['title'] and query.get()=='S205A'
 assert tree.heading('desc','text')==T['en']['desc'] and len(results)==expected
 assert tree.item(tree.get_children()[0],'values')[1]==results[0]['en']
 language_choice.set('简体中文');change_language()
 assert all(status(r)=='参考资料' for r in DATA)
 assert lang=='zh' and tree.heading('desc','text')==T['zh']['desc'] and len(results)==expected
 assert tree.item(tree.get_children()[0],'values')[1]==results[0]['zh']
 root.destroy();sys.exit(0)
run();entry.focus_set();root.mainloop()
