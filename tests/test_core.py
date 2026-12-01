import asyncio
from app.knowledge import search
from app.validation import verdict, route
from app.tracing import Trace

def test_search():
    assert search('LangGraph conditional edges')[0]['id']=='D2'

def test_unknown():
    assert search('unicorn xyzzy')==[]

def test_valid():
    assert verdict('{"valid":true,"feedback":"ok"}', '[{"id":"D1"}]', 'Answer [D1]')[0]

def test_invalid():
    assert not verdict('{"valid":true}', '[{"id":"D1"}]', 'Answer [D9]')[0]
    assert not verdict('not json', '', '')[0]

def test_route():
    assert route(False,1,3)=='retry'
    assert route(False,3,3)=='finish'
    assert route(True,1,3)=='finish'

def test_trace():
    async def operation(): return 'ok'
    t=Trace('demo')
    assert asyncio.run(t.run('test',operation))=='ok'
    assert t.events[0]['trace_id']=='demo'
    assert t.events[0]['latency_ms']>=0
