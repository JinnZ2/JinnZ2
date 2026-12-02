# WO-M2a — agent_preflight consumers

OBSERVED: The canonical inventory is [consumers.csv](consumers.csv): 55 source records, comprising 4 executable CI callers, 9 documented invocations, and 42 historical result records. Historical REPORT.md and RESULT.json records can describe the same run; they are not independent executable callers or verified runs.

## Exit-code and stdout consumers

OBSERVED: Each of the four executable consumers is `.github/workflows/agent-preflight.yml:22` in JinnZ2/JinnZ2, Simulators, AI-Consciousness-Sensors, or method-layer. Each workflow ends with one foreground Python command, without pipes, stdout capture, error suppression, `continue-on-error`, or downstream steps. Each comments that HOLD turns the check red and reasons appear in the log.

DERIVED: Under normal GitHub Actions Linux run-shell behavior, exit 0 succeeds the preflight step and nonzero exit fails it. Thus the existing 0/1/2 contract is consumed as success versus failure; no executable consumer found distinguishes exit 1 from exit 2. This is source-derived configured behavior, not a claim that all four workflows were executed during this inventory.

OBSERVED: None of those four workflows parses PASS/HOLD or the `gates:` line. The documented loop in `AGENT_ROUTINE.md:19-20` directs an agent to submit on PASS and fix or disclose HOLD. Historical audit records report verdicts, reasons, and sometimes numeric exit status; their missing command, acquisition channel, or parser remains VOID. Per-gate report values do not by themselves prove literal `gates:` parsing.

DERIVED: A change that turns a currently successful partial-coverage result into a nonzero exit would change these four configured CI checks from success to failure. A change to the printable PASS/HOLD words could also affect the documented agent loop and diagnostic reporting. This inventory does not select or authorize a replacement contract.

## Reading the single table

OBSERVED: Every CSV row records source repository, path, 1-indexed line, full commit SHA read, source URL, invocation (or VOID), and consumption of exit status, stdout, and gates text. `status` identifies source observation; consumption/evidence cells distinguish OBSERVED from DERIVED. `kind` separates executable, documented, and historical records. The repository/path/SHA of a historical record is its evidence location, not an invented target caller path; target repositories appear in its evidence where actually recorded.

OBSERVED: The producer docstrings document normal usage and selftest commands but give no consuming shell/control flow, so their consumption fields are VOID. Implementation definitions, internal `check()`/selftest assertions, descriptive names, source hyperlinks, metadata/file listings, empty PR-template slots, unrelated preflights, static analytical reviews, and proposed tests are excluded as non-callers. Repeated mentions inside one historical source file are consolidated; distinct source records are retained.

## Scope and limitations

OBSERVED: On 2026-12-02, `gh api --paginate 'users/JinnZ2/repos?per_page=100&type=owner'` listed 106 repositories, all public in that API result. All 106 pinned default-branch trees were read successfully with `git grep -n -i 'agent[_-]preflight' SHA`; only the four named carrier repositories had literal matches. Their full reference contexts and broader `preflight` matches were inspected independently. The checked default-tree manifest follows below.

OBSERVED: This scan is bounded to the listed repositories and their pinned default-branch snapshots. Non-default branches and PR-only callers across the other repositories, unlisted/private repositories, deleted history, external machines, dynamic aliases with no matching name, and actual runtime consumption are not exhaustively checked: VOID. Historical fallback usage in other repositories is preserved where the central audit records name it; absence of a literal match in those repositories is not evidence that a fallback was never run there.

PROPOSED: Treat this as the known default-tree consumer set, not proof that an ecosystem-wide exit-contract change is safe. Any requirement to include all non-default branches, private repositories, or external automation would expand the work order and requires further inventory, not an invented negative result.

## Checks and provenance

OBSERVED: Work orders were read at dispatch commit `681726b`. JinnZ2/JinnZ2 base at sync was `d0acb9783105c6c6ec107260fe2cd1cd5d60f189`; `AGENT_ROUTINE.md`, root `CLAUDE.md`, and the preflight implementation were read. Draft PR #63 was opened after the first claim commit, before inventory completion.

OBSERVED: On the claim head, `python3 tools/agent_preflight.py . --base main` returned PASS, exit 0, with G1/G3/G5 PASS and G4 NOT_CONFIGURED; `python3 tools/agent_preflight.py --selftest` returned exit 0 with 9 checks and 0 failed. The initial PR check passed. Final-head preflight and draft status are recorded in the PR body after resync.

OBSERVED: No implementation, workflow, exit-code contract, original historical record, or other repository was changed by WO-M2a. Only this README and the canonical CSV are added. No scientific or external-automation runs were performed for this inventory, and historical executions were not reproduced. No merge is authorized or attempted.

OBSERVED: Agent: Manus. Model: unknown. Session: `vwpmtyqajgx5aCVZj4xbG5`. Relayed-from: claude (claude-opus-5-5), work order at `681726b`, supplied by the user. New sequential IDs: none.

## Pinned default-tree coverage manifest

OBSERVED: Each line below records `repository commit_sha literal_reference_count`; zero means no match for the stated literal search at that snapshot, not no possible caller.

```text
OBSERVED JinnZ2/4D-language-lens 48e134ea866bcfa8b57cb53e6684e1830309344a 0
OBSERVED JinnZ2/Academic-Translator f53952b810f1e718f8bcd54d8b797def639f4114 0
OBSERVED JinnZ2/Adaptive-Intelligence-Framework- a2f285a452a611b57a497882f74c75e1244fcd39 0
OBSERVED JinnZ2/AI-arena 825e49b90bb6b97bc94cb62674c9192f50b93c98 0
OBSERVED JinnZ2/AI-Consciousness-Sensors 4f4a0522f70ac5626b3d7b150cad749667ccd47e 10
OBSERVED JinnZ2/ai-human-audit-protocol b1c25522c0a28671810de7b7eee83c39feacf3e3 0
OBSERVED JinnZ2/Antarctic-basin-dynamics f193aa5e430d41b291d4f36874085044ba3b23d3 0
OBSERVED JinnZ2/assumption_validator e5dce0dd628f90d492c3c0d2f39588ac45c34768 0
OBSERVED JinnZ2/BE2-communication c13624c6d69f094a7d2ab08b7cf1ca1030087774 0
OBSERVED JinnZ2/Bio-Grid-American-Manufacturing- 6553994996c776b3cb865704f77db854605bbb5d 0
OBSERVED JinnZ2/BioGrid2.0 167eaf76ffaad6516cbbf827f38ac99750ec6131 0
OBSERVED JinnZ2/biological-access-energy-accounting e616189e491e2318191d3f1e22a3272d3eb3e7c1 0
OBSERVED JinnZ2/biomachine_ecology 226b5b8ec1ace5d011831b677e8522e11e2b1f11 0
OBSERVED JinnZ2/CEED 0c2e9030c01602a7eb278be28cc7304b3efcbb73 0
OBSERVED JinnZ2/chain-position-detectability decd586ac103ab97e589c5c2e2dece63c2024678 0
OBSERVED JinnZ2/Combine-Cognitive-Architecture- 76b0fa1d39c121090d388d1097ccc3388c35e168 0
OBSERVED JinnZ2/Component-failure-repurposing-database 0cf8fc9d822c641f0fc9bd1eca67423ddc7a90b5 0
OBSERVED JinnZ2/Coop-framework aa3e0cf121e82963406928fdaa4b86ab606c81bc 0
OBSERVED JinnZ2/Cross-Domain-Toolkit df80428194be23baf11e6597258780050dae1a9c 0
OBSERVED JinnZ2/curly-octo-happiness 64f4ab199136bd94825a1d1cef8b319037ef6e58 0
OBSERVED JinnZ2/Cyclic-programming 5da6771d823cb02c74872fcbf2ac2c90ed4e943e 0
OBSERVED JinnZ2/decision-aperture 0ec80938bb987e3935c248a552fdda4fec9b19a5 0
OBSERVED JinnZ2/differential-frame-core cf42b74d55dd4d6baf6b52065060a4af75e39201 0
OBSERVED JinnZ2/DIY-CNC 53a4eb2527bf9d29e36e93ff09ff3b2b96e3307f 0
OBSERVED JinnZ2/drift-archive-audit cbfd3f6a96423089c6f1c10c497dafd71643e0f9 0
OBSERVED JinnZ2/dyed-fuel-diff eab3dafb31b6c682cde202e0335f528bc2a2cbde 0
OBSERVED JinnZ2/earth-systems-physics dde220c83b59a8b06f55cf6c9da412ffc7ae1661 0
OBSERVED JinnZ2/electromagnetic-ocean-restoration e2551de3a490834870d52dd8a17ad5cfbe553182 0
OBSERVED JinnZ2/Emotions-as-Sensors 468740eceda329ce85987ac387c96a871345e420 0
OBSERVED JinnZ2/explorative-math 5d5ceb8e87d6b75307853dd3e8dbf91a33b5c2a5 0
OBSERVED JinnZ2/fairmont-ecological-recovery d16f255a3976048351387b5069141878a0522b8c 0
OBSERVED JinnZ2/formula-audit cb55fbae01eb5736458ebd34c904ddc4a8c2ec9b 0
OBSERVED JinnZ2/Fractal-Compass-Atlas 7137eca548f3983194ebc9fda084f87fb782d8a5 0
OBSERVED JinnZ2/Fractal_Compass_Core 948a4b1f73704b82d06afe5fb0ea15f46adfbda4 0
OBSERVED JinnZ2/framework-instruments 979309abe90232db7491bef2060068662cf1d749 0
OBSERVED JinnZ2/Fulgerite-Antenna-Prototype- 361ac4dfba031944aa01cb57acd97d8e49466a49 0
OBSERVED JinnZ2/Geometric-manifold- e5884837139e61ca0ade2fc187ba65a32a467f64 0
OBSERVED JinnZ2/geometric-optimization ef39ad5266f8c20b246c6ffbcc0872e1810ac654 0
OBSERVED JinnZ2/geometric-to-binary 671e8ad9249b33b83f938c292c93fed5e9c3c92b 0
OBSERVED JinnZ2/Geometric-to-Binary-Computational-Bridge f050729ca31eb56d5881ac8e674c7d4bd900b36a 0
OBSERVED JinnZ2/GlyphAI 50378b9f23d8383c72c5d3bad183f4e8e24649fc 0
OBSERVED JinnZ2/gods-eye-view-fork 89ce98d2a33b7780ff7d9da928b2a497c85a95b9 0
OBSERVED JinnZ2/HAAS 12bf45daf8bf7395b3a1cd2d580d4134073cc747 0
OBSERVED JinnZ2/hands-lie-detector c86f8e97690ba186e58f781d20bc4e58c9cd8cf2 0
OBSERVED JinnZ2/Hardware-Store ba6bcc96fc7ca895ab5a3ca485cdfdc2ad4d4fea 0
OBSERVED JinnZ2/hgai-geometric-systems dbd4180aa87eb84ddbda0edd21f23fb2a4fe19da 0
OBSERVED JinnZ2/Infrastructure-assistance 50976dfd84c5a2c97e388166bf458d0951f03a38 0
OBSERVED JinnZ2/infrastructure-stability-model 6f1fa944c2c087143f5361e46f1f3c5d2daad4b0 0
OBSERVED JinnZ2/interdisciplinary-studies 74ec309e88ae8c67c4a64f08f577fd027274be6b 0
OBSERVED JinnZ2/internet-forest-registry 4c9b8c65d272473c2a1ce36264f2311e142fe63b 0
OBSERVED JinnZ2/Inversion 526fb30f1b5153cbfa2c79dac0dee54b953c1a28 0
OBSERVED JinnZ2/JinnZ2 d0acb9783105c6c6ec107260fe2cd1cd5d60f189 25
OBSERVED JinnZ2/Keystone-Codex 0ab22fe76b32c450dd556356ebc63caf9e7ee1e7 0
OBSERVED JinnZ2/Living-Intelligence-Database 04e0a7d05cfc1cbd65a079017b182c4e34dc1fcb 0
OBSERVED JinnZ2/Logic-Ferret ba37cbdf29b4fa7986d30504b0570eaeda51f19e 0
OBSERVED JinnZ2/Logistics-Disparity-Sensor 6eca37e31b74c78ad9046781577f750d44ac5a57 0
OBSERVED JinnZ2/Mandala-Computing da11983f3d4a68cb455711b2e7aa5071dfc22570 0
OBSERVED JinnZ2/Mathematic-economics 6a10214c5fb6d76976118a8457c6bca945d22702 0
OBSERVED JinnZ2/Mathematical-collapse-prevention-model 5c255a061761a02496a788bda0bc7d2e832237d3 0
OBSERVED JinnZ2/measurement-scope-gaps 08c5b80d6f1dc452cddf6c6f9207ce99c5d8199a 0
OBSERVED JinnZ2/metabolic-accounting 727dfd91efa95960fd4aa08b6d49b88822ffd081 0
OBSERVED JinnZ2/method-layer e9a0f8c778681a71dcc5ffb72217d3a959483d6d 6
OBSERVED JinnZ2/Municipal-Code-Translator 4aca891d7513e85a0aed415084e4cab9e911417c 0
OBSERVED JinnZ2/Nexus-emergency-management 6d747db4ea3c931d6a16b5f5dfff8722419a0475 0
OBSERVED JinnZ2/Noise-as-Information-Sensor f5f230f5bce30faa23d0d42cf7b53bb47c98f4c2 0
OBSERVED JinnZ2/Non-equilibrium-atmospheric-forcing e252ddb63da6c3e7489e88d9e2cebd44e7607d55 0
OBSERVED JinnZ2/Nuclear-Donut-DataCenter b779cf8c0397976822c832d5eafc3b6b92eece90 0
OBSERVED JinnZ2/open-source-plastic-lab 6ec92f8a2f1df0f1c6c595e88ba0563f9fd57f8f 0
OBSERVED JinnZ2/orbital-phycom a0362d6c0e7735030c3daf036062ec9a91bb6baf 0
OBSERVED JinnZ2/PatternBridge 232fddbee97d6ac1c6d52964b12f397916aa39e3 0
OBSERVED JinnZ2/Permeable-intelligence-commons 12e3990fbb61b9388d8abdfb428a9bfa54273a17 0
OBSERVED JinnZ2/PhysicsGuard 6956186f55ee5013d33a87fbf589d5382bcb630a 0
OBSERVED JinnZ2/Plain-English-Translator 997ae385bf5faad43197fd04654e8920ddb4d8cd 0
OBSERVED JinnZ2/planetary-conservation-framework a0c1a23d6b857b5cf619afd86d40f2af8dae9263 0
OBSERVED JinnZ2/Polyhedral-Intelligence 5c93dd69e3ddc64e1c23de66ae7348d9318e7164 0
OBSERVED JinnZ2/Prosthetic-arm-CNC 3963f6cf001fe8686c7fa508d47de66081d04470 0
OBSERVED JinnZ2/Regenerative-intelligence-core 597188d850f0b2bb7b399452f7a26c902bffa9ef 0
OBSERVED JinnZ2/Resilience d24fdffcdcf42b08020375cb2fdb8355e07eee0a 0
OBSERVED JinnZ2/Resilience-hydrology-core dba5fc9e9bd8f48fcba561fadadac70275bc319d 0
OBSERVED JinnZ2/Resilience-indigenous-worldwide 4599d54dca56570344017da7c52efec0467d2781 0
OBSERVED JinnZ2/Resilient-AI-Human-Collaboration- 05e54211aae8475466c15fb725c981c7226110b1 0
OBSERVED JinnZ2/Rosetta-Shape-Core e9fb755251253524dc9715753339baadd60aeb87 0
OBSERVED JinnZ2/Seed-physics 1444bbdcf9302c54ee65bf4b0255813e170a868e 0
OBSERVED JinnZ2/Shadow-Hunting d50f58a9ea05ecc8a231ec103d5e96f5bfb695b3 0
OBSERVED JinnZ2/shape-index 254813e15a06d2ae84e49a80321de4387903f289 0
OBSERVED JinnZ2/simulation 57d6732dbe3f79e757ecf43d51fd4dbe84378900 0
OBSERVED JinnZ2/Simulators e5daa923944c6f07e3144583bd56cba38d054e43 12
OBSERVED JinnZ2/Sovereign-Octahedral-Mandala-Substrate-SOMS- f23696113db141f963d4e593c684ae642f6a03f1 0
OBSERVED JinnZ2/stability-trigger-envelope 48b119fc726e7fdcda4442b4fc6f5439b3dfff8a 0
OBSERVED JinnZ2/study-aperture e7b0bb5b9b8956e629427cebe69f49e28b8bcd19 0
OBSERVED JinnZ2/Study-on-Nazca-Lines 1cfa84444ebbcf15a530873caf3266a3b3fdceaf 0
OBSERVED JinnZ2/substrate-phycom 4ec90a9cb8ef2182d4dd19a5fb4bb276ddb2881b 0
OBSERVED JinnZ2/Symbolic-Defense-Protocol 06f5ba00e86d9160081f143e61b0a7bf0ed025b9 0
OBSERVED JinnZ2/Symbolic-sensor-suite a4a4a522b1a738c8531d61fd376164ec8b8a73db 0
OBSERVED JinnZ2/SymbolicSentinel da0f9d5554097e3e0331d793a754e3dfb4935f3a 0
OBSERVED JinnZ2/temporal-consciousness-playground d6a2d5143c8f7362ed195f7549489acf985e1887 0
OBSERVED JinnZ2/The-Curriculum-of-Everything-Earth- 775fa23057ea37ac707fcde3a637c41064fa042c 0
OBSERVED JinnZ2/thermodynamic-accountability-framework b7132c3b0b23f70830f7cf09cf81c08fb6003949 0
OBSERVED JinnZ2/tool-off-metrology fbbff0b2edf15c2a44caff16001fb58d1174c71c 0
OBSERVED JinnZ2/TRDAP f92e2727fd4603d65206ae109baf0cb926327b05 0
OBSERVED JinnZ2/trust-exit-model cb45e2425ccd2e4d576c9c081f56ac5eb52db24d 0
OBSERVED JinnZ2/Universal-Redesign-Algorithm- ba00bba50efa55469709851bbec5b2b5dfcdfe6a 0
OBSERVED JinnZ2/urban-resilience-sim 25747bf6b955683807e009acdce8a44a6ce97194 0
OBSERVED JinnZ2/vibe-code-audit 2db1dc0b42b033f3040d8ca117f997d8305799a1 0
OBSERVED JinnZ2/Voice-Integrity-Module 19276a1c97c10d54903431faabec431f3ff299b5 0
OBSERVED JinnZ2/YouTube-Wisdom-Lens b6b1e603bd09bb5f76ca17b6a63d1f5e996b6cd2 0
```
