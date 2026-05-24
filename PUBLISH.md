# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\mawsim"
git add .
git commit -m "feat: initialize Mawsim crowd simulation MVP"
gh repo create "Wsh7Ash/mawsim" --public --source=. --remote=origin --push --description "Simulation-first crowd flow, evacuation, and heat-risk planning digital twin."
./scripts/create-roadmap-issues.sh
```
