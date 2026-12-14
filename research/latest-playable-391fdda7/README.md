# Latest-Playable research and harness

The [harness source](../../toolchain/harness) includes the repairs tested against [GitLab 391fdda7](https://gitlab.com/aretemaxxing-group/rise-of-mankind/-/tree/391fdda70e8f94903976947752a991c86835d883). The original toolkit revision was [74cb2bf0](https://github.com/GertaBool/RoM/commit/74cb2bf0e515167311a0d211c5bb07edd5c721c6). Earlier Stage 2 results have their own baseline. Keep the datasets separate.

## Where to start

Download each HTML file and open it locally in a browser.

| Question | Report | Data and tools |
|---|---|---|
| What happened during 200 turns? | [Harness results](Harness-results.md) and [operating notes](harness-kit/README.md) | [Earth18 explorer](Earth18.html) · [Recordings](Harness-evidence.zip) · [Research binaries](Harness-build.zip) |
| How do C++, Python and XML connect? | [Assessment](Assessment.md) and [codemap repair plan](Codemap-repair-plan.md) | [Source explorer](Playable.html) · [Repair kit](Codemap-repair-kit.zip) · Source atlas below |
| How did the earlier decision recorder work? | [Stage 2 agenda](Stage2-agenda.md) | [Stage 2 evidence](Stage2-agenda.zip) |
| How are strategic priorities weighted? | [Policy analysis](Policy-analysis.md) | [Policy evidence](Policy-evidence.zip) |
| How do cities evaluate expansion and governors? | [Settlement and governors](Settlement-and-governors.md) | [Settlement evidence](Settlement-evidence.zip) |
| How are improvement upgrades calculated? | [Gameplay upgrades](Gameplay-upgrades.md) | [Upgrade evidence](Upgrade-evidence.zip) |

## Restore and check the source atlas

From this directory, run the following in a Unix shell. GitHub's file size limit requires three ordered parts. The manifest checks each part and the original ZIP as well as both explorers, reports and other ZIPs.

    cat Source-atlas.zip.part-00 Source-atlas.zip.part-01 Source-atlas.zip.part-02 > Source-atlas.zip
    sha256sum -c SHA256SUMS

## Verify the archived live campaigns without Wine

Use a fresh directory for extraction. Keep Python assertions enabled.

    unzip -q Harness-evidence.zip -d replay
    cd replay
    sha256sum -c SHA256SUMS
    cd harness-kit
    python3 verify.py campaign/turns.jsonl control200/turns.jsonl
    python3 launch.py campaign live 200 --audit --check
    python3 launch.py control200 live 200 --check

## Rebuilding and running

The [kit](harness-kit/) contains the instrumentation, wrappers and analysis scripts. The source patch is retained for comparison with the original toolkit. This branch already includes it. From the repository root, prepare an empty working directory as follows.

    mkdir -p work/harness-kit/snapshot/toolchain work/long
    cp -R research/latest-playable-391fdda7/harness-kit/. work/harness-kit/
    cp -R toolchain/harness work/harness-kit/snapshot/toolchain/
    unzip -q research/latest-playable-391fdda7/Harness-build.zip long/earth18.scn -d work

Follow the [operating notes](harness-kit/README.md) for the separate production checkout, base assets, SDK, Wine, compiler, Python and runtime libraries. The build wrapper expects the original environment layout. Run it from a fresh build directory using the pinned inputs.

Harness-build.zip preserves the paired research executable, instrumented DLL, import library, generated inert stubs, scenario and build hashes for comparison. Keep it separate from a fresh build. The runner checks source inputs as well as binaries before starting. The ZIP alone cannot run a campaign. Never install this DLL in the retail game. The inert stubs only support runs without live Python.
