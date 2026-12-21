# `darts` CLI

One file, Python 3 standard library only. It uses the public `/api/v1` API, downloads the reviewed zip for a skill, checks its RSA signature against `/keys/darts-public-key.json` and confirms the content hash before installing.

## Get it

```
curl -fsSL https://raw.githubusercontent.com/alphaahad/darts/main/cli/darts.py -o darts
chmod +x darts
```

Windows PowerShell:

```
Invoke-WebRequest https://raw.githubusercontent.com/alphaahad/darts/main/cli/darts.py -OutFile darts.py
```

No npm or pip package is published; the single file is the distribution.

## Use it

```
./darts search "accessibility audit"
./darts search "" --market finance --class A --licence MIT
./darts install pdf --dir ~/.claude/skills
./darts verify ~/.claude/skills/pdf
./darts verify pdf
```

`search` options: `--market`, `--class A|B|C`, `--licence`, `--limit`, `--json`.
`install` verifies the signature over the skill id, risk class and content hash, downloads `dart-<id>.zip`, extracts it safely, hashes the extracted files and only then copies them into place. It also prints the required credit line (author, licence, source URL).
