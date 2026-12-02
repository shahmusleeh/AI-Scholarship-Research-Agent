"""ScholarScout: local, goal-driven scholarship planning agent."""
import csv, io, re, json
from pathlib import Path
from datetime import date
from difflib import SequenceMatcher

DATA = '''name,field,country,language,tuition,stipend,months,deadline,moi
Harbor Graduate Award,Sports Science,China,English,0,3000,24,2027-03-15,Yes
Cedar Research Award,Public Health,China,English,0,2500,36,2027-04-01,Yes
Summit Study Award,Sports Management,China,English,12000,1500,24,2027-02-28,No
Maple Research Award,Exercise Physiology,China,Chinese,0,3000,36,2027-05-01,No
'''
# All records are fictional fixtures, amounts in CNY.
class ScholarScout:
    def __init__(self, output_dir='agent_output', today=None):
        self.output_dir=Path(output_dir); self.output_dir.mkdir(parents=True,exist_ok=True)
        self.today=today or date.today(); self.trace=[]
        self.catalog=list(csv.DictReader(io.StringIO(DATA)))
    def search(self, query):
        q=query.lower(); rows=self.catalog
        fields=[r['field'] for r in rows if r['field'].lower() in q]
        names=[r['name'] for r in rows if r['name'].lower() in q]
        if names: rows=[r for r in rows if r['name'] in names]
        elif fields: rows=[r for r in rows if r['field'] in fields]
        if 'english' in q: rows=[r for r in rows if r['language']=='English']
        if 'fully funded' in q: rows=[r for r in rows if int(r['tuition'])==0 and int(r['stipend'])>0]
        if 'moi' in q: rows=[r for r in rows if r['moi']=='Yes']
        return rows
    def calculate(self, rows, monthly_cost):
        return [{'name':r['name'],'monthly_balance':int(r['stipend'])-monthly_cost,'total_balance':(int(r['stipend'])-monthly_cost)*int(r['months'])-int(r['tuition'])} for r in rows]
    def check_deadlines(self, rows):
        return sorted([{'name':r['name'],'deadline':r['deadline'],'days_left':(date.fromisoformat(r['deadline'])-self.today).days} for r in rows],key=lambda r:r['days_left'])
    def write_report(self, content):
        path=self.output_dir/'scholarship_report.txt'; path.write_text(content,encoding='utf-8'); return str(path)
    def call(self, name, *args):
        result=getattr(self,name)(*args); self.trace.append({'tool':name,'result':result}); return result
    def run(self, query):
        self.trace=[]; q=query.lower(); sections=['DEMO DATA ONLY: fictional awards; currency CNY.']
        # Lightweight intent recognition; no fixed per-task tool sequence.
        intents={'search':('find','search','list','compare','award','scholarship','program','funded','english','moi'), 'calculate':('budget','balance','afford','cost','expense','saving'), 'check_deadlines':('deadline','days left','urgent','closing','due'), 'write_report':('save','export','report','file')}
        active={k for k,words in intents.items() if any(w in q for w in words)}
        if not active: return 'Try asking for scholarships, budgets, deadlines or a saved report.'
        # Search is a dependency of every supported analytical goal.
        rows=self.call('search',query)
        if not rows: return '\n'.join(sections+['No matching awards in the local catalog.'])
        sections += [f"{r['name']} | {r['field']} | {r['language']} | tuition total {r['tuition']} | monthly stipend {r['stipend']} | MOI {r['moi']}" for r in rows]
        if 'calculate' in active:
            m=re.search(r'(?:cost|expenses?|budget|spend)(?:\s+(?:of|is|are))?\s*(?:cny\s*)?([\d,]+)',q)
            if m:
                cost=int(m.group(1).replace(',',''))
                for r in self.call('calculate',rows,cost): sections.append(f"{r['name']}: monthly balance {r['monthly_balance']}; degree balance {r['total_balance']}")
            else: sections.append('Please specify monthly cost, e.g. cost 1800.')
        if 'check_deadlines' in active:
            for r in self.call('check_deadlines',rows): sections.append(f"{r['name']}: {r['deadline']} ({r['days_left']} days left)" if r['days_left']>=0 else f"{r['name']}: {r['deadline']} (closed)")
        if 'write_report' in active: sections.append('Saved: '+self.call('write_report','\n'.join(sections)))
        return '\n'.join(sections)

TASKS=[
 'Find English fully funded scholarships accepting MOI',
 'Compare English Sports Management scholarships with monthly cost 1800',
 'List deadlines for English scholarships',
 'Find English fully funded Public Health scholarships, cost 2000, check deadline and save report',
]
if __name__=='__main__':
    agent=ScholarScout(today=date(2026,12,2))
    for i,q in enumerate(TASKS,1):
        print(f'\nTEST {i}: {q}\n{agent.run(q)}\nTOOLS: '+ ' -> '.join(t['tool'] for t in agent.trace))
