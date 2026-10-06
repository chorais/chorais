import re

with open('chord/parser/ast.py', 'r') as f:
    content = f.read()

replacement = """        result = {
            'type': 'scena',
            'name': {'name': self.name, 'version': self.version},
            'body': body,
        }
        if self.extends is not None:
            result['extends'] = f"{self.extends['name']}@{self.extends['version']}"
        return result"""

content = re.sub(
    r'        return \{\n            \'type\': \'scena\',\n            \'name\': \{\'name\': self\.name, \'version\': self\.version\},\n            \'body\': body,\n        \}',
    replacement,
    content
)

with open('chord/parser/ast.py', 'w') as f:
    f.write(content)
