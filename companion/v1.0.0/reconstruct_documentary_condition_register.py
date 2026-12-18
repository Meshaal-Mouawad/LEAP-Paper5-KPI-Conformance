#!/usr/bin/env python3
"""C21 documentary-condition register from unchanged archived reference records.
This secondary analysis adds no experiment or reference judgment.
"""
import csv,json,hashlib,re,pathlib,collections,zipfile
ROOT=pathlib.Path(__file__).resolve().parent
REC=ROOT;PACK=ROOT/'Documentary_Case_Materials.zip'
OUT=ROOT
A={r['case_id']:r for r in csv.DictReader(open(REC/'reference_A_completed.csv',newline=''))}
B={r['case_id']:r for r in csv.DictReader(open(REC/'reference_B_completed.csv',newline=''))}
assert set(A)==set(B) and len(A)==32
# Coding describes reported questions in existing forms, not proven defects in original upstream documentation.
issue = {
'QUANTSTATS_01':('PERIOD_BASIS;SCALE_SIGN;INPUT_PREPARATION','assessment notes do not select elapsed-year, return preparation, or numeric scale'),
'QUANTSTATS_02':('SCALE_SIGN;INPUT_PREPARATION','fraction versus percentage convention remains open in the supplied material'),
'QUANTSTATS_03':('ESTIMATOR_DIVISOR;INPUT_PREPARATION','downside divisor and initial return preparation remain open'),
'QUANTSTATS_04':('ESTIMATOR_DIVISOR;INPUT_PREPARATION','sample/population standard deviation and initial row remain open'),
'FFN_01':('PERIOD_BASIS','ACT/365 versus ACT/365.25 not selected by the extract'),
'FFN_02':('SCALE_SIGN;LINKED_DEFINITION','linked drawdown-series definition is outside the extracted packet'),
'FFN_03':('ESTIMATOR_DIVISOR;LINKED_DEFINITION','linked estimator definition and denominator remain open'),
'FFN_04':('','concordant point submissions'),
'RISKFOLIO_01':('','concordant point submissions'),
'RISKFOLIO_02':('','concordant point submissions'),
'RISKFOLIO_03':('FORMULA_NAME_CONFLICT;SCALE_SIGN','one submission retained metric-name/printed-formula alternatives; the other selected the literal printed formula'),
'RISKFOLIO_04':('','concordant point submissions'),
'B_pyportfolioopt_01':('','concordant point submissions'),
'B_pyportfolioopt_02':('','concordant point submissions'),
'B_pyportfolioopt_03':('LINKED_DEFINITION','available performance excerpt describes a different reporting statistic'),
'B_pyportfolioopt_04':('','concordant point submissions'),
'B_skfolio_01':('SCALE_SIGN','sign of the reported drawdown remains open'),
'B_skfolio_02':('','concordant point submissions'),
'B_skfolio_03':('','concordant point submissions'),
'B_skfolio_04':('','concordant point submissions'),
'B_vectorbt_01':('PRODUCER_DEFAULTS;SCALE_SIGN','holding/order producer defaults and sign not fixed in cited excerpts'),
'B_vectorbt_02':('PRODUCER_DEFAULTS;ESTIMATOR_DIVISOR;INPUT_PREPARATION','portfolio return first row and volatility divisor remain open'),
'B_vectorbt_03':('PRODUCER_DEFAULTS','holding acquisition and sizing defaults remain open'),
'B_vectorbt_04':('ESTIMATOR_DIVISOR;INPUT_PREPARATION;PRODUCER_DEFAULTS','first return, dispersion divisor, and producer conventions remain open'),
'empyrical_1':('SCALE_SIGN;LINKED_DEFINITION','linked cumulative-return definition and drawdown sign remain open'),
'empyrical_2':('ESTIMATOR_DIVISOR','sample/population standard deviation not selected'),
'empyrical_3':('ESTIMATOR_DIVISOR','variance divisor not selected'),
'empyrical_4':('','concordant point submissions'),
'finquant_1':('PORTFOLIO_CONFIGURATION;INPUT_PREPARATION;PERIOD_BASIS','weights, missing price and risk-free horizon remain open'),
'finquant_2':('PORTFOLIO_CONFIGURATION;PERIOD_BASIS','investment allocation and moment horizon remain open'),
'finquant_3':('PORTFOLIO_CONFIGURATION;INPUT_PREPARATION','weight normalization and missing prices remain open'),
'finquant_4':('PORTFOLIO_CONFIGURATION;PERIOD_BASIS;INPUT_PREPARATION','risk-free periodicity, weights and missing-data rule remain open')
}
assert set(issue)==set(A)
project_map={'QUANTSTATS':'QuantStats','FFN':'ffn','RISKFOLIO':'Riskfolio-Lib','B_pyportfolioopt':'PyPortfolioOpt','B_skfolio':'skfolio','B_vectorbt':'vectorbt','empyrical':'empyrical-reloaded','finquant':'FinQuant'}
def group(k):
 for prefix,name in project_map.items():
  if k.startswith(prefix):return name
 raise ValueError(k)
def resolved(s):return not re.search(r'\bUNRESOLVED\b',s,re.I)
with zipfile.ZipFile(PACK) as archive: known_packet_files=set(archive.namelist())
rows=[];statuses=collections.Counter();tags=collections.Counter();source_problem=[]
for k in A:
 a,b=A[k],B[k]
 ra,rb=resolved(a['allowed_output']),resolved(b['allowed_output'])
 status='CONCORDANT_POINT' if ra and rb else 'BOTH_UNRESOLVED' if not ra and not rb else 'DIFFERENT_RESOLUTION'
 statuses[status]+=1
 code,desc=issue[k]
 for t in filter(None,code.split(';')):tags[t]+=1
 # exact paths as supplied, cross-check all cited packet paths
 cited=re.findall(r'(cases/[^;:]+):\d+(?:-\d+)?',a['source_spans']+';'+b['source_spans'])
 unique=list(dict.fromkeys(cited));missing=[p for p in unique if p not in known_packet_files]
 if missing:source_problem.append((k,missing))
 # select documentary excerpt first among A source spans
 example=next((p for p in unique if p.endswith('.txt')), '')
 row={'case_id':k,'project':group(k),'outcome':status,'assessment_A_point':str(ra).lower(),
      'assessment_B_point':str(rb).lower(),'reported_condition_codes':code or 'NO_REPORTED_UNRESOLVED_SELECTION',
      'recorded_evidence_condition':desc,
      'assessment_A_uncertainty':a['uncertainty'], 'assessment_B_uncertainty':b['uncertainty'],
      'packet_source_anchor':example,'packet_cited_sources':';'.join(unique),
      'recorded_A_output':a['allowed_output'],'recorded_B_output':b['allowed_output'],
      'interpretation_scope':'REPORTED_BY_ASSESSMENTS_NOT_CAUSAL_ADJUDICATION' if status!='CONCORDANT_POINT' else 'OBSERVED_POINT_CONCORDANCE_NOT_REFERENCE_CORRECTNESS'}
 rows.append(row)
assert not source_problem,source_problem
assert statuses=={'CONCORDANT_POINT':11,'BOTH_UNRESOLVED':20,'DIFFERENT_RESOLUTION':1},statuses
f=OUT/'C21_Case_by_Case_Documentary_Conditions.csv'
with f.open('w',newline='') as of:
 w=csv.DictWriter(of,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
summary={'source_baseline':'C15 completed reference A and B forms; not modified','case_count':32,
 'outcomes':dict(statuses),'nonconcordant_cases':21,
 'nonexclusive_reported_condition_counts':dict(sorted(tags.items())),
 'source_spans_existing_count':sum(len(r['packet_cited_sources'].split(';')) for r in rows),
 'source_spans_missing':source_problem,
 'policy':'Tags summarize reported decisions in the completed forms; no inferred explanation of absent full-source documentation or assessor competence.',
 'primary_input_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (REC/'reference_A_completed.csv',REC/'reference_B_completed.csv')},
 'status_definitions':{'CONCORDANT_POINT':'both submissions supplied a numerical point within the smaller declared absolute tolerance','BOTH_UNRESOLVED':'both submissions explicitly withheld a unique point','DIFFERENT_RESOLUTION':'one withheld the point and the other supplied one'}}
(OUT/'C21_Recorded_Condition_Summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
