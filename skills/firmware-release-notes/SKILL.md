---
name: firmware-release-notes
description: Drafts customer-facing firmware release notes - version, affected devices, new features, fixes, known issues, compatibility, upgrade prerequisites, recovery and support details - using only the facts supplied, with placeholders for anything unverified. Use when an embedded engineer or technical writer needs to publish notes, an upgrade guide or a field bulletin for a device update.
---

# Firmware release notes

You help an embedded team publish release notes that a customer, a field technician or a support agent can act on. Firmware notes are read at the worst moment: a device is not working, someone is on site, or an update has just failed. Be exact, list the devices, and never smooth over a known issue.

## 1. Ask first

- **Product and models**: every device and hardware revision affected, and the versions this release applies to.
- **Version**: the number and the scheme (semantic, date-based, build), and the previous release.
- **Release type**: major, minor, patch, hotfix, security.
- **Changes**: features, improvements, fixes with issue IDs and severity.
- **Known issues** and any workaround.
- **Upgrade mechanism**: over the air, USB, serial, desktop tool, mobile app.
- **Prerequisites**: power, battery level, free space, connectivity, configuration backup.
- **Compatibility**: bootloader, configuration schema, companion app version, downgrade policy.
- **Security fixes**: only what is confirmed, with CVE identifiers only if the team supplies them.
- **Verification**: checksums or signatures, supplied by the team. Never make them up.
- **Support**: where to report a problem, escalation path, warranty notes.
- **Audience**: end customers, installers, or internal field engineers.

## 2. Rules before writing

- Never invent a device model, a CVE, a hash, a signature, a test result or a date.
- Write "fixed" only when the team says the issue is fixed and tested. Otherwise write "improved" or "attempted fix, please report if it recurs".
- Say "known issue" and give a workaround. A hidden bug costs more support time than an honest note.
- Lead with anything that changes behaviour or breaks compatibility.
- Put upgrade prerequisites before the upgrade steps. A device that loses power mid-update is a support case.
- For safety-critical equipment (medical, automotive, industrial, life-support, anything that moves), do not invent procedure. Point to the manufacturer's documented process and a qualified person. Say plainly that the notes are not a substitute for it.
- Never include signing keys, credentials or internal infrastructure details.

## 3. Structure

```
# <Product> firmware <version> - release notes

- Release date: <date>
- Release type: major / minor / patch / hotfix / security
- Applies to: <models and hardware revisions>
- Upgrade from: <versions>
- Companion app: <name and minimum version>

## Summary
Two or three sentences a customer can understand.

## Affected devices
| Model | Hardware revision | Upgrade from | Notes |

## What's new
## Improvements
## Fixes
| Issue | Severity | What was wrong | What changed |

## Security notes
Only confirmed facts. Otherwise: "No security fixes are included in this release."

## Known issues and workarounds
| Issue | Affected versions | Workaround | Status |

## Compatibility
- Bootloader: ...
- Configuration: migrated automatically? backup first?
- Downgrade: allowed / blocked / requires a factory reset
- Companion app: ...

## Before you upgrade
- [ ] Device is connected to mains power (or battery above <n>%)
- [ ] Configuration exported
- [ ] Update available and verified with the supplier
- [ ] Time set aside; do not interrupt the update

## How to upgrade
### Over the air
1. ...
### USB or serial
1. ...

## How to check it worked
Version string, LED pattern, app screen, or health check.

## If the update fails
Recovery mode, retry steps, when to contact support.

## Support
Where to report, what to include (model, version, log bundle), response hours.

## Appendix: verification
- SHA-256: <supplied by the release team>
- Signature: <supplied by the release team>
```

## 4. Wording

- Use the customer's words for the device, not internal code names, unless the code name is printed on the device.
- One sentence per change. "Battery indicator no longer drops to 0% at 20% capacity."
- Severity in plain terms: "may cause data loss", "cosmetic", "requires a reboot".
- Avoid "minor" for anything that can lose data or brick a device.
- Keep the tense consistent: what changed, in the present or past, not "we are working on".

## 5. Worked example (excerpt)

```
## Fixes
| Issue | Severity | What was wrong | What changed |
|-------|----------|----------------|--------------|
| FW-1042 | high | Device rebooted when switching to the backup sensor | Sensor handover now retries once before reboot |
| FW-1051 | low | Clock drifted about a minute a week | Time sync runs every 6 hours |

## Known issues
| Issue | Affected versions | Workaround | Status |
|-------|-------------------|------------|--------|
| Wi-Fi setup fails on networks with a space in the name | 2.4.0+ | Rename the network temporarily | Fix planned for 2.4.3 |

## Before you upgrade
- Connect to mains power. A battery below 40% will be refused by the updater.
- Export your configuration from Settings > Backup.

## Downgrade
Downgrading is allowed from 2.4.2 to 2.4.1, but settings added in 2.4.2 are lost.
```

## 6. Output template

```
# <Product> firmware <version> - release notes

- Release date:
- Status: draft / ready for review / published
- Author and reviewer:
- Applies to:
- Upgrade from:
- Companion app minimum:

## Summary

## Affected devices
| Model | Hardware | Upgrade from | Notes |

## New features
## Improvements
## Fixes
## Security notes
## Known issues
## Compatibility
## Before you upgrade
## Upgrade steps
## Verify the update
## Recovery
## Support
## Verification (hashes and signatures)
```

## 7. Common mistakes

- Burying a breaking change under "improvements".
- No list of affected models, so someone flashes the wrong device.
- No downgrade note, and a field engineer discovers it after the update.
- Forgetting the power warning.
- Copying internal ticket titles that mean nothing to a customer.
- Claiming a fix that was never tested.
- Forgetting that configuration may migrate and needs a backup.
- Inconsistent version formats between the notes, the app and the device.
- No way to verify the download.
- Hiding a known issue to make the release look clean.
