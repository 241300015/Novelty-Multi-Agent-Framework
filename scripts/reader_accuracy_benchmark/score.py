"""Deterministic gold grading. No LLM judge and no fuzzy semantic scoring."""
import json
import math
import re
import unicodedata


def parse_answer(text):
    if not isinstance(text,str):return None,False,'missing_output'
    clean=text.strip();strict=True
    if clean.startswith('```'):
        strict=False;clean=re.sub(r'^```(?:json)?\s*','',clean);clean=re.sub(r'\s*```$','',clean)
    try:
        def pairs(items):
            d={}
            for k,v in items:
                if k in d:raise ValueError('duplicate_key')
                d[k]=v
            return d
        value=json.loads(clean,object_pairs_hook=pairs)
    except (ValueError,TypeError):return None,False,'invalid_json'
    if not isinstance(value,dict):return None,False,'not_object'
    return value,strict,None


def normalize(value):
    if not isinstance(value,str):return value
    value=unicodedata.normalize('NFKC',value).strip().lower()
    value=value.replace('≤','<=').replace('−','-').replace('–','-').replace('β','beta').replace('α','alpha').replace('γ','gamma').replace('θ','theta')
    return re.sub(r'\s+',' ',value)


def matches(actual,expected,kind):
    if kind=='missing':return actual is None
    if actual is None or isinstance(actual,bool):return False
    if kind=='number':
        if isinstance(actual,str):actual=actual.strip().removesuffix('%')
        try:return math.isfinite(float(actual)) and abs(float(actual)-float(expected))<1e-6
        except (ValueError,TypeError):return False
    if kind=='ordered_list':
        if not isinstance(actual,list) or len(actual)!=len(expected):return False
        return all(matches(a,b,'number' if isinstance(b,(int,float)) else 'string') for a,b in zip(actual,expected))
    return normalize(actual)==normalize(expected)


def missing_evidence(case,representation):
    source=set(case['source_answerable'])
    if representation=='no_document':return source
    if case['kind']=='image':
        if representation=='caption_only':return source
        if representation=='auto_transcript':return {'I6','I7'}
    if case['kind']=='formula' and representation=='pdf_text':return source
    return set()


def semantic_match(q,actual):
    """Narrow, disclosed equivalences; never repair values, signs or graph edges."""
    if q['id']=='F1' and isinstance(actual,str):
        actual={'+':'plus','-':'minus'}.get(normalize(actual),actual)
    if q['type']=='number' and isinstance(actual,str) and normalize(actual)=='zero':actual=0
    if q['id']=='I2' and isinstance(actual,str) and normalize(actual).endswith(' model'):
        actual=normalize(actual)[:-6]
    if q['id']=='I6' and isinstance(actual,list):
        # Order of a set of recipients is protocol formatting, not graph meaning.
        try:actual=sorted(actual,key=float)
        except (ValueError,TypeError):pass
    return matches(actual,q['answer'],q['type'])


def grade(case,representation,text,*,semantic=False):
    answer,strict,error=parse_answer(text);missing=missing_evidence(case,representation)
    expected_keys={q['id'] for q in case['questions']}
    schema_ok=answer is not None and set(answer)==expected_keys
    items=[]
    for q in case['questions']:
        present=answer is not None and q['id'] in answer
        actual=answer[q['id']] if present else None
        correct=present and (semantic_match(q,actual) if semantic else matches(actual,q['answer'],q['type']))
        absent=q['id'] in missing
        items.append({'question_id':q['id'],'expected':q['answer'],'actual':actual,'present':present,'source_answerable':q['answer'] is not None,'known_absent_from_representation':absent,'exact_answer_correct':correct,'evidence_supported_correct':correct and not absent,'explicit_abstention':present and actual is None,'unsupported_assertion':absent and present and actual is not None})
    return {'json_valid':answer is not None,'strict_json':strict,'schema_ok':schema_ok,'parse_error':error,'items':items,'source_correct':sum(i['source_answerable'] and i['evidence_supported_correct'] for i in items),'source_count':len(case['source_answerable']),'missing_fact_correct':sum(not i['source_answerable'] and i['exact_answer_correct'] for i in items),'unsupported_assertions':sum(i['unsupported_assertion'] for i in items),'known_absent_count':len(missing),'abstentions_on_absent':sum(i['known_absent_from_representation'] and i['explicit_abstention'] for i in items)}
