# IDE Bridges, Mission Control & Contract-First Codegen

## 1. One-Command Repo Setup (`madcat init`)
Initialize `.madcat/config.json`, `madcat.spec.json`, `AGENTS.md`, `CLAUDE.md`, and `.cursorrules` in any target repository:
```bash
./bin/madcat init --root /path/to/repo --android /path/to/android --ios /path/to/ios
```

## 2. Contract-First 1:1 Codegen (`madcat codegen`)
Generate identical Kotlin, Swift, TypeScript contracts and parity test fixtures from a single `madcat.spec.json`:
```bash
./bin/madcat codegen --spec examples/madcat.spec.json --out generated
```

## 3. Direct Xcode & Android Studio Bridges
- **Xcode / iOS Simulator**:
  - `./bin/madcat xcode list-simulators`
  - `./bin/madcat xcode boot "iPhone 16"`
  - `./bin/madcat xcode test --repo /path/to/ios --scheme App --only-testing:AppUITests`
  - `./bin/madcat xcode screenshot --out artifacts/ios.png`
  - `./bin/madcat xcode crashes`
- **Android Studio / Gradle / ADB**:
  - `./bin/madcat android list-devices`
  - `./bin/madcat android test --repo /path/to/android` *(unit)*
  - `./bin/madcat android test --repo /path/to/android --ui` *(UI tests)*
  - `./bin/madcat android screenshot --out artifacts/android.png`

## 4. Visual Figma-to-Simulator Diffing
Compare a Figma export PNG against a captured Simulator/Emulator screenshot:
```bash
./bin/madcat visual-diff --figma figma/checkout.png --actual artifacts/ios.png --tolerance 2.0
```

## 5. MadCat Mission Control (Companion IDE)
Launch the local-first companion HUD:
```bash
./bin/madcat ui --workspace . --port 4242
```
