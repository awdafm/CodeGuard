import bandit
import tempfile

def check_code_security(code):
    issues = []

    # Create a temporary file to write the Python code snippet
    with tempfile.NamedTemporaryFile(mode='w') as f:
        f.write(code)
        f.seek(0)  # Reset the file pointer to the beginning of the file
        filename = f.name

        # Run bandit to check for security issues
        results = bandit.core.manager.BanditManager(bandit.config.BanditConfig(), [filename])
        
        # Analyze the results and categorize the issues
        for issue in results.results:
            if issue.issue_severity == 'LOW':
                severity = 'Low'
            elif issue.issue_severity == 'MEDIUM':
                severity = 'Medium'
            elif issue.issue_severity == 'HIGH':
                severity = 'High'

            issue_data = {
                'filename': issue.filename,
                'line_number': issue.line_number,
                'issue_severity': severity,
                'issue_text': issue.issue_text,
            }

            issues.append(issue_data)

            

    return issues



