"""Synthetic overlay contract tests. No production data, network, or scoring efficacy claim."""
from pathlib import Path
import copy, json
from datetime import datetime
from jsonschema import Draft202012Validator, FormatChecker, ValidationError
schema=json.loads((Path(__file__).resolve().parents[1]/"schema/collective-tempo.experimental.schema.json").read_text())
Draft202012Validator.check_schema(schema)
validator=Draft202012Validator(schema, format_checker=FormatChecker())

def validate(record):
    validator.validate(record)
    ct=record.get("collective_tempo")
    if ct is None: return
    start=datetime.fromisoformat(ct["window"]["start"].replace("Z","+00:00"))
    end=datetime.fromisoformat(ct["window"]["end"].replace("Z","+00:00"))
    if end<=start: raise ValueError("nonpositive window")
    members=ct.get("members",[])
    ids={m["entity_id"] for m in members}
    if len(ids)!=len(members): raise ValueError("duplicate canonical entity")
    for m in members:
        if m["membership_status"] in ("observed","inferred") and not m["evidence_refs"]:
            raise ValueError("missing membership evidence")
    meaningful=False
    adjacency={m:set() for m in ids}
    for edge in ct.get("relationships",[]):
        if edge["source"] == edge["target"] or not {edge["source"],edge["target"]}<=ids:
            raise ValueError("invalid relationship endpoints")
        if edge["status"] in ("observed","inferred") and not edge["evidence_refs"]:
            raise ValueError("missing relationship evidence")
        if edge["status"] in ("observed","inferred") and edge["relationship_type"]!="temporal_association" and edge["evidence_refs"]:
            meaningful=True
            adjacency[edge["source"]].add(edge["target"])
            adjacency[edge["target"]].add(edge["source"])
        latency=edge.get("latency_ms")
        if latency is not None and (latency["lower"]>latency["upper"] or edge.get("clock_uncertainty_ms") is None):
            raise ValueError("invalid or unbounded physical latency")
    if ct["scope"]=="collective" and not meaningful:
        raise ValueError("no corroborating non-temporal relationship")
    if ct["scope"]=="collective":
        seen=set(); todo=[next(iter(ids))]
        while todo:
            node=todo.pop()
            if node not in seen:
                seen.add(node); todo.extend(adjacency[node]-seen)
        if seen!=ids: raise ValueError("unconnected collective member")
    objective=ct.get("objective",{})
    if objective.get("status") in ("documented","inferred") and not objective["evidence_refs"]:
        raise ValueError("missing objective evidence")

base={"pt_event_id":"synthetic-1","framework_version":"0.3","defensive_impact":{"coverage":"unknown"}}
valid={"pt_event_id":"synthetic-2","framework_version":"0.4.0","collective_tempo":{
    "scope":"collective","method_version":"experimental-0.4.0-rc1","group_id":"example-group",
    "membership_version":"1","window":{"start":"2026-12-28T00:00:00Z","end":"2026-12-28T00:01:00Z"},
    "members":[{"entity_id":"a","entity_type":"workload","membership_status":"observed","evidence_refs":["e1"]},{"entity_id":"b","entity_type":"workload","membership_status":"observed","evidence_refs":["e2"]}],
    "relationships":[{"source":"a","target":"b","relationship_type":"artifact_lineage","status":"observed","evidence_refs":["e3"]}],
    "objective":{"status":"documented","description":"synthetic approved build","evidence_refs":["e4"]},
    "baseline_ref":None,"coverage":{"status":"partial","notes":"synthetic, no matched baseline","observed_fraction":None},
    "measurements":[{"name":"cross-entity FCR","status":"unassessed","value":None,"unit":"ms","evidence_refs":[]}],
    "limitations":["no empirical data"]}}
cases=[("legacy preserved",base,True),("valid collective",valid,True)]
def alter(label, f):
    x=copy.deepcopy(valid); f(x["collective_tempo"]); cases.append((label,x,False))
alter("one member",lambda x:x["members"].pop())
alter("duplicate entity",lambda x:x["members"][1].update(entity_id="a"))
alter("unresolved edge",lambda x:x["relationships"][0].update(target="missing"))
alter("temporal-only association",lambda x:x["relationships"][0].update(relationship_type="temporal_association"))
alter("no relationship evidence",lambda x:x["relationships"][0].update(evidence_refs=[]))
alter("unknown encoded as zero",lambda x:x["measurements"][0].update(value=0))
alter("invalid window",lambda x:x["window"].update(end="2026-12-28T00:00:00Z"))
alter("latency without clock uncertainty",lambda x:x["relationships"][0].update(latency_ms={"lower":1,"upper":2}))
alter("reversed interval",lambda x:x["relationships"][0].update(latency_ms={"lower":2,"upper":1},clock_uncertainty_ms=1))
alter("disconnected member",lambda x:x["members"].append({"entity_id":"c","entity_type":"unknown","membership_status":"unknown","evidence_refs":[]}))
alter("objective lacks evidence",lambda x:x["objective"].update(evidence_refs=[]))
for label,record,expected in cases:
    try: validate(record); ok=True
    except (ValidationError,ValueError): ok=False
    assert ok==expected, label
    print("PASS",label)
print(f"{len(cases)}/{len(cases)} synthetic structural/semantic tests passed; no empirical detection validation.")
