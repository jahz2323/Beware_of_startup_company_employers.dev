"""Offline tests: these do not contact OpenAI or execute worker code."""
import json, unittest
from types import SimpleNamespace
import run_swarm as s
class FakeUsage:
    def model_dump(self):return {'input_tokens':4,'output_tokens':5}
class FakeResponses:
    def __init__(self,output,status='completed'):
        self.output=output;self.status=status;self.kw=None
    def create(self,**kw):
        self.kw=kw;return SimpleNamespace(output_text=self.output,status=self.status,id='offline-test',usage=FakeUsage())
class Tests(unittest.TestCase):
    def payload(self):
        x={k:[] for k in s.WORKER_KEYS};x.update(role_id='R01',task_status='proposed',result_status='not_run');return x
    def test_mock_valid(self):
        f=FakeResponses(json.dumps(self.payload()));r=s.call(SimpleNamespace(responses=f),'R01','test','gpt-6.2-astra',3000);self.assertTrue(r['usable']);self.assertFalse(f.kw['store']);self.assertEqual(f.kw['max_output_tokens'],3000)
    def test_mock_fabricated_result_rejected(self):
        x=self.payload();x['result_status']='passed';r=s.call(SimpleNamespace(responses=FakeResponses(json.dumps(x))),'R01','test','gpt-6.2-astra',3000);self.assertFalse(r['usable'])
    def test_mock_bad_json_rejected(self):
        r=s.call(SimpleNamespace(responses=FakeResponses('no json')),'R01','test','gpt-6.2-astra',3000);self.assertFalse(r['usable'])
    def test_mock_incomplete_rejected(self):
        r=s.call(SimpleNamespace(responses=FakeResponses(json.dumps(self.payload()),'incomplete')),'R01','test','gpt-6.2-astra',3000);self.assertFalse(r['usable'])
    def test_owner_cannot_promote(self):
        x={k:[] for k in s.OWNER_KEYS};x['gate_status']={k:False for k in ('original_gates_changed','M1','M2','independent_scientific_approval')};self.assertTrue(s.valid_output('ROOT',x));x['gate_status']['M2']=True;self.assertFalse(s.valid_output('ROOT',x))
    def test_roster(self):
        self.assertEqual(len(s.ROSTER),50);self.assertEqual(len(set(x['deliverable'] for x in s.ROSTER.values())),50)
        for r in s.ROSTER.values(): self.assertTrue(all(x in s.ROSTER for x in r['dependencies']))
    def test_dag(self):
        active=set();done=set()
        def visit(x):
            self.assertNotIn(x,active)
            if x in done:return
            active.add(x)
            for dep in s.ROSTER[x]['dependencies']:visit(dep)
            active.remove(x);done.add(x)
        for x in s.ROSTER:visit(x)
    def test_initial_independent(self):
        self.assertTrue(all(not s.ROSTER[x]['dependencies'] for x in s.DEFAULT.split(',')))
    def test_planning_cost(self):
        c=s.read_context(None);self.assertLess(len(c.encode()),25000);self.assertGreater(s.estimate([s.request_input(r,c) for r in s.ROSTER.values()],3000,50),0)
if __name__=='__main__':unittest.main(verbosity=2)
