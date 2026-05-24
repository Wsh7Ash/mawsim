#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/mawsim"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/mawsim" --title "ORCA comparison study" --label "roadmap" --body "Scope: implement ORCA comparison study for Mawsim. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/mawsim" --title "WebXR training mode" --label "roadmap" --body "Scope: implement WebXR training mode for Mawsim. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/mawsim" --title "transit arrival module" --label "roadmap" --body "Scope: implement transit arrival module for Mawsim. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/mawsim" --title "validated WBGT adapter" --label "roadmap" --body "Scope: implement validated WBGT adapter for Mawsim. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/mawsim" --title "GPU benchmark" --label "roadmap" --body "Scope: implement GPU benchmark for Mawsim. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
