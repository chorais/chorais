import re

with open('chord/parser/ast.py', 'r') as f:
    content = f.read()

# Fix visitScenaProvidersBlock
content = re.sub(
    r'provider_value = self\.visit\(entry_ctx\.mapValue\(\)\)',
    r'provider_value = self.visit(entry_ctx.value())',
    content
)

# Fix visitIdentityField
content = re.sub(
    r'def visitIdentityField\(self, ctx: ChordParser\.IdentityFieldContext\):\n        return \{\'identity\': IdentityBlockNode\(self\.visit\(ctx\.mapValue\(\)\)\)\.to_dict\(\)\}',
    r"def visitIdentityField(self, ctx: ChordParser.IdentityFieldContext):\n        return {'identity': IdentityBlockNode(self.visit(ctx.value())).to_dict()}",
    content
)

# Also fix visitGraphEdge
content = re.sub(
    r'def visitGraphEdge\(self, ctx: ChordParser\.GraphEdgeContext\):\n        return \(\'edge\', \{\n            \'source\': self\.visit\(ctx\.mapKey\(0\)\),\n            \'target\': self\.visit\(ctx\.mapKey\(1\)\)\n        \}\)',
    r"""def visitGraphEdge(self, ctx: ChordParser.GraphEdgeContext):
        source = self.visit(ctx.mapKey(0)) if ctx.mapKey(0) else self.visit(ctx.nameWithVersion(0))
        target = self.visit(ctx.mapKey(1)) if ctx.mapKey(1) else self.visit(ctx.nameWithVersion(1))
        # Account for when nameWithVersion is the only or second element
        if ctx.nameWithVersion():
            if not ctx.mapKey(0) and len(ctx.nameWithVersion()) > 0:
                source = self.visit(ctx.nameWithVersion(0))
                if not ctx.mapKey(1) and len(ctx.nameWithVersion()) > 1:
                    target = self.visit(ctx.nameWithVersion(1))
                elif ctx.mapKey(1) and len(ctx.nameWithVersion()) > 0:
                    target = self.visit(ctx.mapKey(1))
            elif ctx.mapKey(0) and len(ctx.nameWithVersion()) > 0:
                target = self.visit(ctx.nameWithVersion(0))

        return ('edge', {
            'source': source,
            'target': target
        })""",
    content
)

with open('chord/parser/ast.py', 'w') as f:
    f.write(content)
