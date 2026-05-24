$ErrorActionPreference = "Stop"
python -m unittest discover -s tests -v
if (Get-Command node -ErrorAction SilentlyContinue) {
  node --check "apps/studio/app.js"
  Push-Location "apps/studio"
  node build.mjs
  Pop-Location
}
if (Get-Command docker -ErrorAction SilentlyContinue) {
  docker compose -f infra/docker-compose.yml config | Out-Null
}
