# CI/CD Pipeline with Azure DevOps

A small Python app that goes from commit to production through an Azure DevOps
YAML pipeline, with automated tests, two environments and a manual approval.

This is a hands-on lab project. The app is simple on purpose, because the focus is the
delivery process around it.

## How it works

```mermaid
flowchart LR
    A[Pull request] --> B[Build and test]
    B -->|Passed| C[Merge to main]
    C --> D[Build and test]
    D --> E[Deploy to dev]
    E --> F{Manual approval}
    F -->|Approved| G[Deploy to prod]
```

| Stage | What happens |
|---|---|
| Build and test | Runs the unit tests and publishes the app as a build artifact |
| Deploy to dev | Starts the artifact and checks its `/health` endpoint |
| Deploy to prod | Waits for approval, then runs the same check on the same artifact |

## Key points

- **Build once, deploy many:** dev and prod use the same artifact, so what was tested is what gets released.
- **Protected main branch:** a build validation policy blocks a merge until the tests pass.
- **Pull requests only run the build:** dev and prod are skipped until the change is in `main`.
- **Approval before prod:** set on the Azure DevOps environment, not in the YAML, so a code change can't remove it.
- **Health check after each deployment:** the stage fails if the app doesn't respond or reports the wrong environment.

## Scope

The deploy stages start the app on the build agent, check it and stop it. Nothing is
hosted in Azure, so the lab costs nothing to run. The branch policy and the approval are
settings in Azure DevOps, so they aren't visible in this repository.

A next step would be to deploy the artifact to Azure App Service or AKS.

## Files

| File | Purpose |
|---|---|
| `azure-pipelines.yml` | The three-stage pipeline |
| `app.py` | Web app with a `/health` endpoint |
| `test_app.py` | Unit tests |
| `deploy.py` | Starts the app for one environment and checks its health |

## Run it locally

You need Python 3 and no other packages.

```bash
python -m unittest -v
python deploy.py dev
```

Expected last line:

```
SUCCESS: version 1.1.0 is healthy in dev
```
tested with GitHub actions

## Tools

Azure DevOps (Repos, Pipelines, Environments, branch policies), YAML, Git, Python
