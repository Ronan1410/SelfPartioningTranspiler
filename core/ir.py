class IRFunction:
    def __init__(self, name, args, returns, body_nodes):
        self.name = name
        self.args = args  # [(name, type)]
        self.returns = returns  # str or None
        self.body = body_nodes  # list of IRStmt

class IRStmt:
    def __init__(self, kind, data):
        self.kind = kind
        self.data = data