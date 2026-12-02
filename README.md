# stack

### Everything I build with, in one place.

The `@hugocxl` stack: six independently published libraries, the `@hugocxl/ai` CLI and agent skill, and the shared GitHub Actions workflows and script templates used across all `hugocxl/*` repositories.

[Visit the website](https://hugocxl.github.io/stack/) · [Install Claude plugin](#development)

## Highlights

- **Design system, icons, vectors, sounds, components.** One cohesive system across Web, React, React Native, and Swift (`hugocxlStack`).
- **Agent tooling (`@hugocxl/ai`).** Syncs library skills and checks code and repository hygiene with `npx @hugocxl/ai check`.
- **Shared CI & release automation.** Public reusable GitHub Actions workflows (`.github/workflows/reusable-*.yml`) and canonical script/hook templates (`templates/`) shared by all `hugocxl/*` repos.

| Folder | Package | What it does |
| --- | --- | --- |
| [`brand/`](brand) | [@hugocxl/brand](https://hugocxl.github.io/stack/brand/) | Positioning, pillars, voice, naming, wordmark, imagery, and sound rules |
| [`design-system/`](design-system) | [@hugocxl/design-system](https://hugocxl.github.io/stack/design-system/) | Night: Hedvig Letters Serif and Sans with JetBrains Mono in one weight, monochrome color with one yellow signal, square hairline layout, and the sound of every control |
| [`icons/`](icons) | [@hugocxl/icons](https://hugocxl.github.io/stack/icons/) | Rounded icons for web, React, React Native, and Swift |
| [`vectors/`](vectors) | [@hugocxl/vectors](https://hugocxl.github.io/stack/vectors/) | Isometric line illustrations for web, React, React Native, and Swift |
| [`sounds/`](sounds) | [@hugocxl/sounds](https://hugocxl.github.io/stack/sounds/) | Multi-sampled tactile interface sounds |
| [`components/`](components) | [@hugocxl/components](https://hugocxl.github.io/stack/components/) | React and Swift components built on the design system |
| [`ai/`](ai) | [@hugocxl/ai](https://hugocxl.github.io/stack/) | CLI, skills, and hygiene checks for AI agents |

## Development

Requires Node 22+, `pnpm` (pinned in `package.json`), Python 3.12 (for icon/vector builds), and Xcode with Swift 6+.

```sh
pnpm install
pnpm test
pnpm build:site && pnpm check:site
pnpm test:site
swift test
```

Use in another project:

```sh
npm install @hugocxl/design-system @hugocxl/icons @hugocxl/vectors @hugocxl/sounds
npx @hugocxl/ai init
claude plugin marketplace add hugocxl/stack && claude plugin install stack@hugocxl
```

## Releases

Each library releases independently on push to `main` via its path-filtered workflow in `.github/workflows/`, publishing to npm with trusted provenance and creating a `<folder>-v<version>` GitHub release. Commits follow `<Added|Changed|Removed|Improved|Fixed>: <One user-facing sentence.>` (enforced by `.githooks/commit-msg`).

### macOS app releases

The macOS apps (`tab`, `filmatte`, `quickshot`, `screen-director`) release through `.github/workflows/reusable-release-macos.yml`, which signs with one Developer ID Application certificate and notarizes with one App Store Connect API key. Both live in the maintainer's login keychain (service `hugocxl-apple-release`) and reach every repo's secrets through one script:

```sh
scripts/sync-apple-secrets.sh store-certificate DeveloperID.p12               # after creating a certificate
scripts/sync-apple-secrets.sh store-api-key AuthKey_KEYID.p8 <issuer-id>      # after creating an API key
scripts/sync-apple-secrets.sh                                                 # push to every app repo
```

Local release builds notarize with the notarytool profile `notary` that `store-api-key` saves (`NOTARY_KEYCHAIN_PROFILE=notary`).

Local dev builds sign with the Apple Development certificate through `templates/scripts/dev-signing.sh`, so macOS privacy permissions (Screen Recording, Accessibility, Camera, Microphone) survive rebuilds. Test hosts and validation builds stay ad-hoc and must use their own bundle ID, never the dev app's.

Provisioning profiles are only needed for restricted entitlements (iCloud, push, keychain sharing). Apps without them (`tab`, `filmatte`, `quickshot`, `screen-director`) have none. Apps built in Xcode (`superroutine`) use automatic signing, which needs your Apple ID in Xcode > Settings > Accounts. `macbox` is built outside Xcode, so its Developer ID profile ("MacBox") is managed by hand: regenerate it in the developer portal whenever the Developer ID certificate rotates, then publish it with `macbox/scripts/publish-deps.sh`.

## License

Each package carries its own `LICENSE` file. Made by [Hugo](https://github.com/hugocxl).
