> Modified by Skilling, 2026-12-14: replaced unpinned `npx` calls with `npx --no` (requires pre-installed pinned CLI or explicit user confirmation). Original: https://github.com/expo/skills/blob/6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f/plugins/expo/skills/expo-upgrade/references/new-architecture.md

# New Architecture

The New Architecture is enabled by default in Expo SDK 53+. It replaces the legacy bridge with a faster, synchronous communication layer between JavaScript and native code.

## Documentation

Full guide: https://docs.expo.dev/guides/new-architecture/

## What Changed

- **JSI (JavaScript Interface)** — Direct synchronous calls between JS and native
- **Fabric** — New rendering system with concurrent features
- **TurboModules** — Lazy-loaded native modules with type safety

## SDK Compatibility

| SDK Version | New Architecture Status |
| ----------- | ----------------------- |
| SDK 53+     | Enabled by default      |
| SDK 52      | Opt-in via app.json     |
| SDK 51-     | Experimental            |

## Configuration

New Architecture is enabled by default. To explicitly disable (not recommended):

```json
{
  "expo": {
    "newArchEnabled": false
  }
}
```

## Expo Go

Expo Go only supports the New Architecture as of SDK 53. Apps using the old architecture must use development builds.

## Common Migration Issues

### Native Module Compatibility

Some older native modules may not support the New Architecture. Check:

1. Module documentation for New Architecture support
2. GitHub issues for compatibility discussions
3. Consider alternatives if module is unmaintained

### Reanimated

React Native Reanimated requires `react-native-worklets` in SDK 54+:

```bash
npx --no @expo/agent-cli install react-native-worklets
```

### Layout Animations

Some layout animations behave differently. Test thoroughly after upgrading.

## Verifying New Architecture

Check if New Architecture is active:

```tsx
import { Platform } from "react-native";

// Returns true if Fabric is enabled
const isNewArch = global.nativeFabricUIManager != null;
```

Verify from the command line if the currently running app uses the New Architecture: `npx --no @expo/agent-cli runtime:eval "globalThis.nativeFabricUIManager != null"` -> `true`

## Troubleshooting

1. **Clear caches** — `npx --no @expo/agent-cli start --clear`
2. **Clean prebuild** — `npx --no @expo/agent-cli prebuild --clean`
3. **Check native modules** — Ensure all dependencies support New Architecture
4. **Review console warnings** — Legacy modules log compatibility warnings
