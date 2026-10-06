import re

with open('chord/parser/ast.py', 'r') as f:
    content = f.read()

replacement_assembly = """    def visitAssemblyDecl(self, ctx: ChordParser.AssemblyDeclContext):
        name_ref = self.visit(ctx.nameWithVersion(0))
        extends_ref = self.visit(ctx.nameWithVersion(1)) if ctx.nameWithVersion(1) else None
        
        extends_str = f"{extends_ref['name']}@{extends_ref['version']}" if extends_ref else None
        
        return {
            'type': 'assembly',
            'name': name_ref,
            'extends': extends_str,
            'body': self.visit(ctx.assemblyBody()),
        }"""

content = re.sub(
    r'    def visitAssemblyDecl\(self, ctx: ChordParser\.AssemblyDeclContext\):\n        name_ref = self\.visit\(ctx\.nameWithVersion\(0\)\)\n        extends_ref = self\.visit\(ctx\.nameWithVersion\(1\)\) if ctx\.nameWithVersion\(1\) else None\n        return \{\n            \'type\': \'assembly\',\n            \'name\': name_ref,\n            \'extends\': extends_ref,\n            \'body\': self\.visit\(ctx\.assemblyBody\(\)\),\n        \}',
    replacement_assembly,
    content
)

with open('chord/parser/ast.py', 'w') as f:
    f.write(content)
