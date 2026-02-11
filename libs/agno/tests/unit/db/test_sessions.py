from agno.session.agent import AgentSession
from agno.session.team import TeamSession


def test_agent_session_serialization_empty_runs():
    sess1 = AgentSession(session_id="s3", runs=[])
    dump = sess1.to_dict()
    sess2 = AgentSession.from_dict(dump)
    assert sess1 == sess2


def test_team_session_serialization_empty_runs():
    sess1 = TeamSession(session_id="s3", runs=[])
    dump = sess1.to_dict()
    sess2 = TeamSession.from_dict(dump)
    assert sess1 == sess2


def test_agent_session_from_dict_with_empty_runs_list():
    """from_dict must not crash when runs is [] (not None)."""
    session = AgentSession.from_dict({"session_id": "s4", "runs": []})
    assert session is not None
    assert session.session_id == "s4"
    assert session.runs == []


def test_team_session_from_dict_with_empty_runs_list():
    """from_dict must not crash when runs is [] (not None)."""
    session = TeamSession.from_dict({"session_id": "s5", "runs": []})
    assert session is not None
    assert session.session_id == "s5"
    assert session.runs == []


def test_agent_session_from_dict_with_none_runs():
    session = AgentSession.from_dict({"session_id": "s6", "runs": None})
    assert session is not None
    assert session.runs == []


def test_team_session_from_dict_with_none_runs():
    session = TeamSession.from_dict({"session_id": "s7", "runs": None})
    assert session is not None
    assert session.runs == []
