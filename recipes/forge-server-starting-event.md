# Legacy Forge server-start callback

## Applies when

A Forge mod uses an `@Mod.EventHandler` method taking
`FMLServerStartingEvent`. Start with callbacks that need no world data,
command dispatcher, or other services whose availability depends on lifecycle
timing. For callbacks that do, inspect ordering and service availability on each
target loader before choosing a replacement event.

## Transformation

- Put the loader-independent callback body in `common`. Keep the original mod ID
  in both loader metadata files.
- In the Fabric initializer, register `ServerLifecycleEvents.SERVER_STARTING`
  and delegate to the common callback.
- In the NeoForge mod entry point, register a `ServerStartingEvent` listener on
  `NeoForge.EVENT_BUS` and delegate to the same common callback.
- Keep the registration in each loader module and package common output in both
  JARs.

## Verification

Build both loader JARs and check for the common callback class, the platform
entry point, and the original mod ID in the respective loader metadata. For
runtime verification, start each loader in a disposable server instance and
check that the callback runs once per server start at a point when its required
services are available.

## Evidence

The synthetic Startup Echo fixture (Forge 1.12.2 source revision
`2456a73b575f94966b00c1acd37915f917d17ead`) used the callback to print one message and
had no world or command dependencies. Its port to Minecraft 26.4.1 built with
Fabric Loader 0.20.1, Fabric API 0.170.1+26.4.1, and NeoForge 26.4.1.5-beta.
Both JARs contained the common callback and the correct platform entry point,
and the metadata retained the `startupecho` mod ID. Server startup and callback
timing remain unverified.
