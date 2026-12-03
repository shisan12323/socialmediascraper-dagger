# SocialMediaScraper offline planning for Dagger

Use a typed JSON File in CI to validate and preview a social-data request before enabling any separate paid execution integration. This original MIT module packages the unchanged [SocialMediaScraper](https://socialmediascraper.org/) Node stdio MCP client as Dagger functions. It is a workflow wrapper, not a new data SDK, hosted MCP service, model or Dagger-endorsed integration.

**Local Engine verification passed:** [run 47112293331](https://github.com/shisan12323/socialmediascraper-dagger/actions/runs/47112293331), source `011a27bc35787074ccee40dcf34b4b6be133be07`. All 16 integration checkpoints and the separate original 18 MCP assertions passed on a real Docker-backed local Dagger 0.21.12 Engine hosted on Ubuntu24.04/Docker28.0.4. The client ran as UID1000 on Linux x64/Node22.23.5; the module runtime reported Python3.14.3 and `dagger-io` distribution metadata **0.0.0** (reported as observed, not substituted with the Engine version). Handwritten source/runtime bytes were unchanged and the workspace had no generated changes. Remote-version consumption and Daggerverse indexing are separate checks: this snapshot does not assert catalog inclusion. The versioned commands below describe module v0.1.0; see the current CI/README for later remote/index evidence. No Dagger Cloud, model, paid data call or network namespace isolation was tested or required.

**Remote version verified:** [run 47115378956](https://github.com/shisan12323/socialmediascraper-dagger/actions/runs/47115378956) actually imported `github.com/shisan12323/socialmediascraper-dagger@v0.1.0` (tag commit `52a47d4a2b1648783e2b5bf43b4dd95db3c65aef`) and passed the same 16 integration checkpoints plus the separate original 18 MCP assertions, with the actual versions and non-root client above. This is a second execution of those suites, not 34 additional unique tests. Search, inspect, typed Unicode/spaces File preview and invalid-input rejection ran through the public Git reference on the local Docker-backed Engine. No generated workspace changes were observed. The handwritten module and client runtime critical source bytes match the earlier local verification. This makes the Git-reference module runnable; **Daggerverse catalog/search inclusion remains a separate pending observation**, and is not claimed by the CI success.

## Requirements and cost

The implementation targets stable Dagger CLI/Engine **0.21.12**, a compatible local Docker Engine and **Linux amd64** execution. The module SDK uses Python >=3.14 inside Dagger's own runtime; the client runs Node >=20 in the fixed Linux-amd64 container. No local Python SDK/npm installation is required to call the module. Other architectures, host IDEs, Dagger Cloud and paid API execution are not verified.

The module and adapter are MIT code; Dagger Engine is Apache-2.0. Public source modules and the Daggerverse index are free according to the stable creator documentation. Initial preparation downloads Dagger/SDK/container dependencies, a fixed MCR Node image and one fixed GitHub client bundle. This is **not** a network-isolated container build. The verification workflow removes `DAGGER_CLOUD_*` variables (an empty `DAGGER_CLOUD_ENGINE` still enables Cloud in this version) and explicitly selects `image://registry.dagger.io/engine:v0.21.12`. No Cloud account/engine, model, provider key, new personal token or paid service is required by the default implementation. If you choose a separate commercial Cloud engine, its terms/billing are independent.

The independent social-data backend is paid. A separate account, API key, prepaid credits, explicit opt-in, positive process budget and current-price approval would be required in a separate execution integration. None are supplied or tested here. A preview/process budget is not an account billing cap. This module exposes no key input, arbitrary shell or execution function and does not fetch social data.

## Search → inspect → preview

```sh
dagger -m github.com/shisan12323/socialmediascraper-dagger@v0.1.0 call search \
  --query 'instagram profile' --limit 3
dagger -m github.com/shisan12323/socialmediascraper-dagger@v0.1.0 call inspect \
  --operation-id tiktok_profile
printf '%s\n' '{"handle":"example"}' > parameters.json
dagger -m github.com/shisan12323/socialmediascraper-dagger@v0.1.0 call preview \
  --operation-id tiktok_profile --parameters ./parameters.json
```

`example` is synthetic input, not a real-user response. `search` returns the real client's catalog JSON, `inspect` returns operation input and price metadata, and `preview` returns the actual URL/body/estimate JSON plan. Every successful planning response must report `request_sent: false`. GET parameters are URL encoded. The Dagger result type is a string containing JSON text, suitable for capture in a CI artifact or inspection by a downstream function.

The typed `parameters` File must be an explicit local UTF-8 JSON **object**, no more than 64 KiB. The file is copied only into the container at a fixed path, readable by UID1000, without changing the host file. Node rejects malformed UTF-8/JSON and arrays. Unknown operation IDs, invalid inputs, unsupported platform, changed client bytes and protocol errors fail with a nonzero Dagger error; there is no automatic fallback or paid retry. Do not put credentials in the parameter file.

`query` is 1–200 characters; `limit` is an integer 1–20. Operation IDs are exact strings returned by search. The catalog is a **dated 197-operation snapshot**, not live endpoint discovery. Current parameters, auth headers and prices may change: check the [current provider documentation](https://socialmediascraper.org/docs/) before any separate execution integration.

## Self-test and integrity

```sh
dagger -m github.com/shisan12323/socialmediascraper-dagger@v0.1.0 call verify
```

`verify` runs the unchanged original 18 MCP assertions as UID1000 and reports actual Node/Python/Dagger SDK runtime information. It does not test the paid backend. The historical original smoke marker mentions Homebrew; that marker is preserved because the original file hash is preserved, and no Homebrew installation is implied.

The client bundle is the existing [dependency-complete archive](https://github.com/shisan12323/proto-socialmediascraper-mcp/releases/tag/v0.1.1), 3,191,548 bytes, SHA256 `d3c9416421430b08efc1021b1fad5f8aa619a71c19704fde6d068b75203e9495`. Thirteen original source files, launcher, smoke test, both lock files, eight dependency versions/licenses and license texts are checked. Full archive bytes/hash are validated before extraction; no npm/lifecycle hook runs. Downloads have a 60-second bound and fixed size; archive commands a 15-second SIGKILL bound. Changed fixed files or dependency metadata are errors. Dependency payloads are not individually rehashed after setup, so use only trusted source and a private/trusted local Engine cache.

Node base image is pinned to `mcr.microsoft.com/devcontainers/javascript-node@sha256:d657541570e2e12f881afe70de3abbfc7e55e93b11bade2e1cb26677e273898f`. Setup installs only in the container as root; every public function's client command runs as UID1000. The MCP child environment is filtered, execution is forced off and process budget is zero. Local replies/output are bounded to 15 seconds/4 MiB. The original underlying fourth tool, `execute_request`, remains disabled and is used only by negative assertions in the self-test; public planning functions expose only the three offline tools.

Module version **0.1.0**, client archive **0.1.1** and protocol `serverInfo.version` **0.1.0** are distinct. Dagger/SDK/container preparation may use public network resources; no network namespace isolation is claimed for this module. No paid/provider/model call is made by the selected functions.

## Installation/publication scope

The public workflow first tests the local source, before a semantic version is created or the module is invoked by remote ref. A later remote-ref invocation may index the module automatically in the Daggerverse; any actual catalog acceptance, page or search match must be verified independently. A GitHub repository, prepared README or completed build alone is not a published module listing. This implementation does not create a Codespace, deploy a website, change your HOME/shell profile, or install a local SDK on the publisher's workstation. Container caches may remain in the user's local Engine; removal of this source reference does not erase all Docker/Dagger caches.

Further material: [original MIT Node adapter](https://github.com/aistudio12/socialmediascraper-mcp-node), [20 scenario guides](https://github.com/aistudio12/socialmediascraper-mcp/blob/724ae6103d7f12b5212e3e60ad5399f2b64fd36e/docs/skills/index.md), [SocialMediaScraper website](https://socialmediascraper.org/).

AI-assisted original module on behalf of SocialMediaScraper. Bounded setup and stdio transport reuse the author's tested MIT Fish/Nushell/GitHub CLI wrapper code. The original data client, provenance, licenses and catalog are preserved. Dagger's own SDK is its official toolchain dependency, not a renamed SocialMediaScraper SDK. No human-only authorship, user adoption, endorsement or host-platform test is fabricated.
