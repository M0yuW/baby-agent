from baby_agent.context import ContextPolicy


def test_truncate_keeps_head_and_tail():
    msgs = [{"role": "user", "content": str(i)} for i in range(20)]
    out = ContextPolicy(max_messages=6).apply(msgs)
    assert len(out) == 6
    assert out[0]["content"] == "0"
    assert out[1]["content"] == "1"
    assert out[-1]["content"] == "19"
