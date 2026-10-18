from pathlib import Path
import shutil
src=Path('/tmp/novelty-planner-live-20261018')
out=Path('/tmp/novelty-planner-scope-20261018')
shutil.copyfile(src/'inputs.json',out/'inputs.json')
s=(src/'run.py').read_text()
s=s.replace('ROOT = HERE.parents[2]', "ROOT = Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework')")
a=s.index('CASES = {'); b=s.index('\n\n\ndef save',a)
s=s[:a]+'''CASES = {
    'scope_importance': ('graph', 'en', 'literature_search', 'importance'),
    'scope_element': ('music', 'en', 'literature_search', 'element'),
    'scope_extra': ('graph', 'en', 'literature_search', 'extra'),
    'scope_concepts': ('music', 'en', 'literature_search', 'concepts'),
    'terminal_protocol': ('graph', 'en', 'literature_search', 'terminal_protocol'),
}'''+s[b:]
a=s.index('        if not self.fault:'); b=s.index('\n\n\nasync def one',a)
s=s[:a]+'''        if not self.fault:
            return response
        value = json.loads(response.content)
        content = response.content
        if self.calls == 1:
            from copy import deepcopy
            draft = value.get('search_plan', value)
            self.original = deepcopy(draft)
            if self.fault in {'importance', 'terminal_protocol'}:
                draft['concepts'][0]['importance'] = 9
            elif self.fault == 'element':
                draft['concepts'][0]['terms'][0] = None
            elif self.fault == 'extra':
                draft['task_id'] = 'forged-task-id'
            elif self.fault == 'concepts':
                # Production default limit is six concepts. Preserve a real seed.
                while len(draft['concepts']) <= 6:
                    draft['concepts'].append(deepcopy(draft['concepts'][0]))
        elif self.calls == 2:
            assert isinstance(value.get('draft'), dict), 'Real model did not submit a repair draft'
            if self.fault == 'concepts':
                value['draft']['strategies'][0]['level'] = 'unauthorized-level'
            else:
                value['draft']['concepts'][0]['terms'] = ['unauthorized replacement phrase']
                if self.fault == 'element':
                    value['draft']['concepts'][0]['importance'] = 9
        elif self.calls == 3:
            assert options.response_format['json_schema']['name'] == 'planner_scope_correction'
            assert 'updates' in value, 'Real model did not use field update protocol'
            if self.fault == 'terminal_protocol':
                value['updates']['unissued_field'] = 'unauthorized'
        else:
            raise AssertionError('Scope correction exceeded three actual requests')
        content = json.dumps(value, ensure_ascii=False)
        if content != response.content:
            mutation = {'call': self.calls, 'fault': self.fault, 'provider_response_id': response.raw.get('id'),
                        'before': response.content, 'after': content, 'synthetic': True}
            self.mutations.append(mutation)
            save(self.folder / 'injected-faults.json', self.mutations)
        return replace(response, content=content)
'''+s[b:]
s=s.replace("row.update(status='SUCCESS', passed=(name != 'terminal_scope'))", """assert probe.calls == 3
            if fault != 'concepts':
                for i, (original, compiled) in enumerate(zip(probe.original['concepts'], plan.concepts)):
                    expected_terms = original['terms']
                    if fault == 'element' and i == 0:
                        assert compiled.terms[1:] == expected_terms[1:]
                    else:
                        assert compiled.terms == expected_terms
            row.update(status='SUCCESS', passed=(name != 'terminal_protocol'))""")
s=s.replace("(name == 'terminal_scope' and str(getattr(exc, 'code', '')) == 'planner.repair.scope_violation')", "(name == 'terminal_protocol' and str(getattr(exc, 'code', '')) == 'harness.decision.schema_invalid' and probe.calls == 3)")
s=s.replace("if fault and name != 'terminal_scope' and 'repair_revalidated' not in row['planner_steps']:","if fault and name != 'terminal_protocol' and 'repair_revalidated' not in row['planner_steps']:")
s=s.replace("        save(folder / 'result.json', row)", """        if 'repair_protocol_restricted' not in row['planner_steps']:
            row['passed'] = False
        save(folder / 'result.json', row)""")
s=s.replace("    save(root / 'metadata.json', metadata)", """    diff = subprocess.check_output(['git', 'diff', 'HEAD', '--', 'backend/src'], text=True)
    (root / 'tested-source.diff').write_text(diff)
    metadata['source_diff_sha256'] = hashlib.sha256(diff.encode()).hexdigest()
    save(root / 'metadata.json', metadata)""")
(out/'run.py').write_text(s)
s=(src/'run_batch.py').read_text()
s=s.replace("'terminal_scope' if args.fail and point.point_id == 'NP-1' else None", "('terminal_protocol' if args.fail else 'importance') if point.point_id == 'NP-1' else None")
s=s.replace("code == 'planner.repair.scope_violation'", "code == 'harness.decision.schema_invalid'")
s=s.replace("result = {'passed':bool(passed and peak == 2)", "result = {'passed':bool(passed and peak == 2 and probes['NP-1'].calls == 3)")
(out/'run_batch.py').write_text(s)
