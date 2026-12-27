# cloud-uploader

- **Source:** `bitwize-music` plugin (CC0-1.0) — see `reviews/cloud-uploader/2026-12-27-second-review.md`
- **Date:** 2026-12-27 (rejected following independent second review)
- **Decision:** Rejected.
- **Rule(s):** R9, R11, R13, R18, R21
- **Reason:** Incomplete extraction referencing unbundled `${CLAUDE_PLUGIN_ROOT}/tools/cloud/upload_to_cloud.py` and `setup-guide.md`; instructs unpinned `pip install boto3`, stores plaintext `access_key_id` + `secret_access_key` in `~/.bitwize-music/config.yaml` outside the working folder, and runs `--public` R2/S3 uploads without explicit confirmation.
