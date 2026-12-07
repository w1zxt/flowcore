import json


def run(workflow):
    nodes = workflow['nodes']
    if not isinstance(nodes, list) or len(nodes) > 500:
        raise ValueError('Expected at most 500 nodes')
    by_id = {}
    for node in nodes:
        key = node['id']
        if not isinstance(key, str) or not key or key in by_id:
            raise ValueError('Invalid or duplicate node id')
        by_id[key] = node
    results = {}
    pending = dict(by_id)
    for node in nodes:
        deps = node.get('inputs', [])
        if not isinstance(deps, list) or any(dep not in by_id for dep in deps):
            raise ValueError('Unknown dependency')
    while pending:
        ready = [key for key, node in pending.items() if all(dep in results for dep in node.get('inputs', []))]
        if not ready:
            raise ValueError('Dependency cycle detected')
        for key in ready:
            node = pending.pop(key)
            values = [results[d] for d in node.get('inputs', [])]
            results[key] = execute(node, values)
    return results


def execute(node, values):
    op = node['type']
    if op == 'constant':
        return node.get('value')
    if op == 'concat':
        return node.get('separator', ' ').join(str(v) for v in values)
    if op == 'sum':
        if any(isinstance(v, bool) or not isinstance(v, (int,float)) for v in values):
            raise ValueError('sum requires numeric inputs')
        return sum(values)
    if op == 'collect':
        return values
    if op == 'json':
        return json.dumps(values[0], ensure_ascii=False) if len(values) == 1 else json.dumps(values, ensure_ascii=False)
    if op == 'get':
        if len(values) != 1 or not isinstance(values[0], dict):
            raise ValueError('get requires one object')
        return values[0][node['key']]
    if op == 'uppercase':
        if len(values) != 1 or not isinstance(values[0], str):
            raise ValueError('uppercase requires one string')
        return values[0].upper()
    raise ValueError('Unknown node type: ' + str(op))
