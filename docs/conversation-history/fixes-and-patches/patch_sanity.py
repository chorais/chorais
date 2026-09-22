with open('chord/tools/chord_sanity.py', 'r') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "# Step 1: Parse initial file" in line:
        insert_idx = i - 1
        break

insertion = """
        # Check if file expects a parse error
        expect_parse_error = False
        try:
            with open(filepath, 'r') as f:
                first_line = f.readline().strip()
                if first_line == '// @expect_parse_error':
                    expect_parse_error = True
        except:
            pass
"""

lines.insert(insert_idx, insertion)

for i in range(insert_idx, len(lines)):
    if "ast1 = parse_chord_file(str(filepath))" in lines[i]:
        lines.insert(i + 1, """                if expect_parse_error:
                    self._add_error(
                        filepath, "UnexpectedSuccess",
                        "File parsed successfully but was expected to fail parsing",
                        "Remove the // @expect_parse_error comment if the file should parse correctly"
                    )
                    self.files_failed += 1
                    return False\n""")
        break

for i in range(insert_idx, len(lines)):
    if "except Exception as e:" in lines[i]:
        lines.insert(i + 1, """                if expect_parse_error:
                    # Expected failure, count as success
                    self.files_passed += 1
                    return True\n""")
        break

with open('chord/tools/chord_sanity.py', 'w') as f:
    f.writelines(lines)
