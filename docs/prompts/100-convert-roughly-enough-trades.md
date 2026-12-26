# Pass 100 — Convert Roughly Enough Trades

Status: In progress

Date: 2026-12-26

## Prompt

> $rb-convert rb-roughly-enough-trades

## Material amendment

> confirmed, proceed

Confirmed inputs: rebased project ID `rb-roughly-enough-trades`; Minecraft target `26.4.1`.

## Outcome

- Prepared `.work/rb-roughly-enough-trades` from upstream revision
  `f6dcb302d2306450cb984a15650fca326b09a733` for Minecraft `26.4.1` and
  distribution ID `rb-roughly-enough-trades`.
- Replaced the original Gradle 7.5.1/Loom 0.12 single-project setup with a
  Gradle 9.8, Loom 1.19.7, NeoForge ModDev 2.0.150 scaffold and `common`,
  `fabric`, and `neoforge` modules. Moved upstream `src/` into `fabric/src/`.
- The scaffold configures with Temurin 25 unpacked at
  `/tmp/rebased-jdk25/jdk-25.0.5.1+2/Contents/Home`; Gradle cache is
  `/tmp/rebased-gradle-rb-ret` because the default `~/.gradle` location is not
  writable in this environment.
- Last attempted command was
  `JAVA_TOOL_OPTIONS='-Djava.io.tmpdir=/tmp' JAVA_HOME='/tmp/rebased-jdk25/jdk-25.0.5.1+2/Contents/Home' GRADLE_USER_HOME=/tmp/rebased-gradle-rb-ret bash gradlew :fabric:compileKotlin -Pkotlin.compiler.execution.strategy=in-process --no-daemon --console plain`.
  It reaches Kotlin compilation and fails on old Minecraft/REI APIs, including
  `TextComponent`, legacy registry constants and villager trade types, and
  unimplemented current REI `Display` members.
- No Fabric or NeoForge artifact has built. The next work is migrate the REI
  plugin and Minecraft trade APIs, add loader metadata and entry points, then
  compile/package both modules and run available verification.
- Checks: scaffold configuration succeeded with `gradlew projects`; the latest
  compile exposed source errors. `git diff --check` passed at the last recorded
  check. Conversion remains in progress and is not verified.
