# Project Backlog

## Repository-scoped GitHub publishing authentication

**Status:** Open  
**Priority:** High — resolve before the next visualization publishing iteration  
**Observed:** December 3, 2026

### Problem

The GitHub repository can be created through an authenticated browser session, but the local repository cannot push over HTTPS because local Git has no GitHub credential. The GitHub connector/browser authentication is not currently shared with the command-line Git client, and GitHub CLI (`gh`) is not available in the project environment.

Observed failure:

```text
fatal: could not read Username for 'https://github.com': Device not configured
```

### Configuration dependency

Provide one documented, repository-scoped publishing path that does not modify system Python or depend on an unidentified global environment. Preferred options, in order:

1. Make the connected GitHub integration expose repository creation and push/publish actions to this workflow.
2. Add a project-managed GitHub CLI/tooling bootstrap with authenticated browser or device flow and no stored token in the repository.
3. Configure an existing user-managed SSH key for this repository and document the remote setup.

Do not commit credentials, personal access tokens, OAuth codes, or generated authentication state.

### Acceptance criteria

- A fresh checkout can run one documented publish command from the repository root.
- Authentication is attributable to the intended GitHub account and can be verified before publishing.
- The command pushes `main` to the configured `origin` without interactive username/password prompts.
- The setup is project-documented and does not silently alter system Python, global Python packages, or an unrelated virtual environment.
- A verification step confirms the remote branch and local commit match.
- Credential rotation or removal instructions are documented.

### Current workaround

The public repository exists at <https://github.com/dragonflytaxi1-design/washington-banner-school-certification>, but the initial local commit remains to be pushed after this dependency is resolved.
