import re

with open('chord/parser/ast.py', 'r') as f:
    content = f.read()

# ScenaDecl
content = re.sub(
    r'class ScenaDecl\(ASTNode\):\n    name: str\n    version: str',
    r'class ScenaDecl(ASTNode):\n    name: str\n    version: str\n    extends: Optional[Dict[str, str]] = None',
    content
)

# visitScenaDecl
replacement_scena = """    def visitScenaDecl(self, ctx: ChordParser.ScenaDeclContext):
        name_ref = self.visit(ctx.nameWithVersion(0))
        extends_ref = self.visit(ctx.nameWithVersion(1)) if ctx.nameWithVersion(1) else None
        scena_body = self.visit(ctx.scenaBody())
        scena_decl = ScenaDecl(
            name=name_ref['name'],
            version=name_ref['version'],
            extends=extends_ref,"""

content = re.sub(
    r'    def visitScenaDecl\(self, ctx: ChordParser\.ScenaDeclContext\):\n        name_ref = self\.visit\(ctx\.nameWithVersion\(\)\)\n        scena_body = self\.visit\(ctx\.scenaBody\(\)\)\n        scena_decl = ScenaDecl\(\n            name=name_ref\[\'name\'\],\n            version=name_ref\[\'version\'\],',
    replacement_scena,
    content
)

# visitAssemblyDecl
replacement_assembly = """    def visitAssemblyDecl(self, ctx: ChordParser.AssemblyDeclContext):
        name_ref = self.visit(ctx.nameWithVersion(0))
        extends_ref = self.visit(ctx.nameWithVersion(1)) if ctx.nameWithVersion(1) else None
        return {
            'type': 'assembly',
            'name': name_ref,
            'extends': extends_ref,
            'body': self.visit(ctx.assemblyBody()),
        }"""

content = re.sub(
    r'    def visitAssemblyDecl\(self, ctx: ChordParser\.AssemblyDeclContext\):\n        return self\._body_node\(\'assembly\', ctx\.nameWithVersion\(\), ctx\.assemblyBody\(\)\)',
    replacement_assembly,
    content
)

with open('chord/parser/ast.py', 'w') as f:
    f.write(content)
