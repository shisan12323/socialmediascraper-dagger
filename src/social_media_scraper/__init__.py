"""Original MIT Dagger module; the fixed existing MCP client is not a new provider SDK."""
from __future__ import annotations

import importlib.metadata
import json
import sys
from pathlib import Path
from typing import Annotated

import dagger
from dagger import Doc, dag, function, object_type

BASE_IMAGE = "mcr.microsoft.com/devcontainers/javascript-node@sha256:d657541570e2e12f881afe70de3abbfc7e55e93b11bade2e1cb26677e273898f"


@object_type
class SocialMediaScraper:
    """SocialMediaScraper offline request planning for CI.

    Search a dated 197-operation social-data API catalog, inspect an operation,
    and preview a request from a JSON File before enabling any separate paid
    execution integration. This original MIT module runs the unchanged fixed
    SocialMediaScraper Node stdio MCP client in a Linux-amd64 Node container as
    UID 1000. It does not scrape data, execute API requests, expose a raw shell,
    collect an API key, or call a model.

    ## Install and use

    Requires a compatible Dagger CLI and a local Docker-backed Dagger Engine.
    The implementation targets stable Dagger 0.21.12. Initial setup downloads
    public Dagger/SDK and base-image dependencies plus one fixed GitHub client
    bundle; this is not a claim that container preparation is network-isolated.
    Dagger Cloud is optional and is not needed by this module. Consult current
    Dagger pricing if you choose a separate Cloud engine.

    Search returns JSON catalog metadata; inspect returns input/pricing
    metadata; preview takes an explicit local UTF-8 JSON object File up to
    64 KiB and returns the actual client's JSON URL/body/estimate plan.
    Successful planning results must have `request_sent: false`. The default
    example handle `example` is synthetic input, not a user-data response.
    The verify function executes the original 18 MCP assertions, not a paid
    backend test. Unknown operations, malformed files and changed client bytes
    produce errors, with no automatic retry or fallback data call.

    The adapter archive is 0.1.1; protocol serverInfo.version is 0.1.0. The
    bundled catalog is a dated snapshot. It is not current endpoint discovery,
    live price verification or an account-level billing cap. Only search,
    inspect and preview are exposed; the underlying execute_request tool is
    disabled and used only by negative assertions in the original self-test.
    The Node child environment excludes provider keys and forces execution off
    and process budget zero. Free MIT code does not make the independent data
    service free: separate account/key/prepayment/explicit opt-in and current
    price approval would be required in a separate execution integration.

    Full installation, examples, errors and verification scope are in the
    [source repository](https://github.com/shisan12323/socialmediascraper-dagger).
    [SocialMediaScraper website](https://socialmediascraper.org/) and
    [current provider documentation](https://socialmediascraper.org/docs/).
    AI-assisted original wrapper; not a Dagger-endorsed integration. No other
    operating system, Dagger Cloud, model, live data or paid execution test is
    implied by local Engine verification.
    """

    def _client(self) -> dagger.Container:
        container = (
            dag.container(platform=dagger.Platform("linux/amd64"))
            .from_(BASE_IMAGE)
            .with_user("root")
            .with_env_variable("SOCIALMEDIASCRAPER_DAGGER_CACHE", "/opt/client")
            .with_env_variable("SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS", "false")
            .with_env_variable("SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD", "0")
            .with_env_variable("NODE_OPTIONS", "")
        )
        runtime = Path(__file__).with_name("runtime")
        for name in ["cache.cjs", "cli.cjs", "__socialmediascraper_rpc.cjs", "__socialmediascraper_package.json", "command.cjs", "verify.cjs"]:
            container = container.with_new_file("/app/" + name, runtime.joinpath(name).read_text(encoding="utf8"))
        wrapper = "#!/bin/sh\nexport SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS=false SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD=0\nunset SOCIALMEDIASCRAPER_API_KEY NODE_OPTIONS\nexec node /opt/client/launcher.cjs \"$@\"\n"
        return (
            container.with_exec(["node", "/app/command.cjs", "setup"])
            .with_new_file("/usr/local/bin/socialmediascraper-mcp-offline", wrapper, permissions=0o755)
            .with_user("1000:1000")
        )

    @function
    async def search(
        self,
        query: Annotated[str, Doc("Text to find in the dated offline catalog; 1–200 characters, not a live social search.")],
        limit: Annotated[int, Doc("Maximum metadata results, integer 1–20.")] = 5,
    ) -> str:
        """Return the real offline MCP catalog search result as JSON text; no API request is sent."""
        if not query.strip() or len(query) > 200 or not 1 <= limit <= 20:
            raise ValueError("query must be 1–200 chars and limit 1–20")
        return await self._client().with_exec(["node", "/app/command.cjs", "search", "--query", query, "--limit", str(limit)]).stdout()

    @function
    async def inspect(
        self,
        operation_id: Annotated[str, Doc("Exact operation ID from search, such as tiktok_profile.")],
    ) -> str:
        """Return schema and dated pricing metadata as JSON; unknown IDs fail without a data request."""
        if not operation_id or len(operation_id) > 200:
            raise ValueError("operation_id must be 1–200 characters")
        return await self._client().with_exec(["node", "/app/command.cjs", "inspect", "--operation", operation_id]).stdout()

    @function
    async def preview(
        self,
        operation_id: Annotated[str, Doc("Exact operation ID; the plan uses the dated snapshot, not a live API call.")],
        parameters: Annotated[dagger.File, Doc("Explicit local UTF-8 JSON object File, at most 64 KiB; do not supply credentials.")],
    ) -> str:
        """Validate a JSON File through the real MCP client and return URL/body/estimate JSON; request_sent is false."""
        if not operation_id or len(operation_id) > 200:
            raise ValueError("operation_id must be 1–200 characters")
        if await parameters.size() > 65536:
            raise ValueError("parameters File must be <=64 KiB")
        return await (
            self._client()
            .with_file("/input/parameters.json", parameters, permissions=0o400, owner="1000:1000")
            .with_exec(["node", "/app/command.cjs", "preview", "--operation", operation_id, "--parameters-file", "/input/parameters.json"])
            .stdout()
        )

    @function
    async def verify(self) -> str:
        """Run the unchanged original 18 MCP assertions as UID1000 with execution disabled; report actual runtime versions."""
        result = await self._client().with_exec(["node", "/app/verify.cjs"]).stdout()
        info = {"module_version": "0.1.0", "python": sys.version.split()[0], "dagger_python_distribution": importlib.metadata.version("dagger-io"), "base_image": BASE_IMAGE, "network_isolation_verified_for_this_module": False}
        return "DAGGER_MODULE_RUNTIME " + json.dumps(info) + "\n" + result
