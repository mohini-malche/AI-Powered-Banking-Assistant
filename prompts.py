TESTCASE_PROMPT = """
Generate test cases strictly in this format:

TC001|Scenario|Type|Priority|Automation
TC002|Scenario|Type|Priority|Automation

Return only rows.
Do not return headings.
Do not return explanations.
Do not return 'Here are the test cases'.

Requirement:

{requirement}
"""