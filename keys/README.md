# Darts signing key

## Trust model

- **Who can sign:** only the Darts maintainer (Ahad Nadeem) holds the private key. No CI job, bot or contributor has it.
- **What is signed:** for each approved skill, the message

  ```
  darts-skill-v1
  <skill id>
  <risk class>
  <content sha256>
  ```

  signed with RSASSA-PKCS1-v1_5 + SHA-256 (2048-bit RSA). The signature binds a skill id to its reviewed risk class and exact content hash, so changing any file or metadata breaks verification.
- **Where the key lives:** the private key is kept outside this repository at `~/.darts-signing/private-key.json` (or the path in `DARTS_SIGNING_KEY`). It is never committed, never uploaded to Vercel and never given to contributors.
- **Public key:** `keys/darts-public-key.json`, served at `https://darts.surf/keys/darts-public-key.json`.
- **Published signatures:** `signatures/registry.json` in the repository, and one file per skill at `https://darts.surf/signatures/<id>.json`.

## Signing a release

After the skill records are final and `python scripts/recompute_hashes.py --check` passes:

```
python scripts/sign_registry.py sign
python scripts/build_site.py
```

The signature files are committed with the release and deployed with the site.

## Rotation

1. Run `python scripts/sign_registry.py keygen --force` to create a new key pair. The public key file changes to the new `key_id`.
2. Record the old `key_id` under `"retired"` in `keys/darts-public-key.json` (keep its public values there for verifying older releases).
3. Re-sign the registry with `python scripts/sign_registry.py sign` and deploy.
4. Announce the new key id in `DECISIONS.md` and `CHANGELOG.md`.

If the private key is ever exposed, rotate immediately, re-sign, and mark all signatures made with the old key id as untrusted.

## Verifying by hand

```
curl -s https://darts.surf/signatures/pdf.json
curl -s https://darts.surf/keys/darts-public-key.json
```

Or install the single-file CLI and run `darts verify <id>` / `darts verify <folder>`.
