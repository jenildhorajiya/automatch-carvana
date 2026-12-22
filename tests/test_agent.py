import json
from types import SimpleNamespace as Obj
import sys
from agent import run_agent
from engine import search_inventory


def test_agent_executes_real_tool_loop_with_mocked_model(monkeypatch):
    """The orchestration is tested without external network calls or pretending AI ran."""
    cars, _ = search_inventory(25000, 'SUV', 35, 'fuel')
    assert len(cars) >= 2
    def call(name, args, call_id):
        return Obj(type='function_call', name=name, arguments=json.dumps(args), call_id=call_id)

    responses = iter([
        Obj(output=[call('search_inventory', {'priority': 'fuel'}, 'c1')], output_text=''),
        Obj(output=[call('calculate_monthly_payment', {'vehicle_id': cars[0]['id']}, 'c2'),
                    call('calculate_monthly_payment', {'vehicle_id': cars[1]['id']}, 'c3')], output_text=''),
        Obj(output=[call('compare_tradeoffs', {'vehicle_ids': [cars[0]['id'], cars[1]['id']]}, 'c4')], output_text=''),
        Obj(output=[Obj(type='message')], output_text='Choose the top hybrid, but verify the terms.'),
    ])

    class FakeResponses:
        def create(self, **kwargs):
            return next(responses)

    monkeypatch.setitem(sys.modules, 'openai', Obj(OpenAI=lambda **kwargs: Obj(responses=FakeResponses())))
    monkeypatch.setenv('OPENAI_API_KEY', 'test-key-not-real')
    prefs = dict(max_price=25000, body='SUV', min_mpg=35, priority='fuel', down_payment=3000,
                 apr=7.5, months=60, notes='Need efficiency')
    narrative, trace = run_agent(prefs, cars)
    assert narrative == 'Choose the top hybrid, but verify the terms.'
    assert [t['tool'] for t in trace] == ['search_inventory', 'calculate_monthly_payment',
                                           'calculate_monthly_payment', 'compare_tradeoffs']
    assert trace[0]['result']['matching_count'] >= 2
    assert all(v['price'] <= prefs['max_price'] for v in trace[0]['result']['vehicles'])


def test_agent_ignores_model_attempt_to_change_ranking_priority(monkeypatch):
    cars, _ = search_inventory(25000, 'SUV', 35, 'fuel')
    responses = iter([
        Obj(output=[Obj(type='function_call', name='search_inventory', arguments='{"priority":"space"}', call_id='c1')], output_text=''),
        Obj(output=[Obj(type='function_call', name='calculate_monthly_payment', arguments=json.dumps({'vehicle_id': cars[0]['id']}), call_id='c2'),
                    Obj(type='function_call', name='calculate_monthly_payment', arguments=json.dumps({'vehicle_id': cars[1]['id']}), call_id='c3')], output_text=''),
        Obj(output=[Obj(type='message')], output_text='Done.'),
    ])
    monkeypatch.setitem(sys.modules, 'openai', Obj(OpenAI=lambda **kwargs: Obj(responses=Obj(create=lambda **kwargs: next(responses)))))
    monkeypatch.setenv('OPENAI_API_KEY', 'test-key-not-real')
    prefs = dict(max_price=25000, body='SUV', min_mpg=35, priority='fuel', down_payment=3000, apr=7.5, months=60, notes='')
    _, trace = run_agent(prefs, cars)
    assert trace[0]['result']['vehicles'][0]['id'] == cars[0]['id']
