Tôi đã đọc đủ toàn bộ 21 sections + WCS v4.0. Đây là cây thư mục đầy đủ, có chú thích nguồn gốc từng file.

```plaintext
deltaengine/                                   ← project root
│
├── src/
│   │
│   ├── core/                                  ══ TẦNG 1: Core Pipeline (Điều 1) ══
│   │   │                                         Domain-agnostic. Không biết "kim cương"
│   │   │
│   │   ├── constants.ts          ✅ DONE       §0  — Parameter Registry `const P {}`
│   │   │                                           CONFIRMED/ESTIMATE/WARNING labels
│   │   │
│   │   ├── types.ts              ✅ DONE       §1  — ImageBuffer, SpectralData, MultiScaleStack
│   │   │                                       §8  — FeatureBundle (raw math output)
│   │   │                                       §10 — DecisionEngine<T,O>, DecisionInput, Decision
│   │   │
│   │   ├── buffer-pool.ts        ✅ DONE       §2  — Nexus05BufferPool (Singleton, Zero-GC)
│   │   │                                       §3  — EngineInitializer.boot() + assertBooted()
│   │   │
│   │   ├── SATBuilder.ts         ✅ DONE       §5 helpers — gaussianBlurInPlace()
│   │   │                                                   sobelGradients()
│   │   │                                                   makeGaussianKernel1D()
│   │   │
│   │   ├── domain-config.ts      ⬜ THIẾU      §4  — DomainConfig interface
│   │   │                                           DiamondConfig (sigmaDerivative=0.7)
│   │   │                                           WoodConfig   (sigmaIntegration=8.0)
│   │   │                                           PaperConfig  (cohThreshold=0.30)
│   │   │
│   │   ├── telemetry.ts          ⬜ THIẾU      —   ProcessingTelemetry
│   │   │                                           perf measurement utilities
│   │   │                                           RAM delta measurement helper
│   │   │
│   │   ├── module03/             ⬜ IN PROGRESS §5  — computeStructureTensor()
│   │   │   ├── index.ts                            M03: Normalization step
│   │   │   └── __tests__/                          Structure Tensor + Orientation + Coherence
│   │   │       └── computeStructureTensor.test.ts
│   │   │
│   │   ├── module05/             ⬜ TODO        §6  — extractTopology()
│   │   │   ├── index.ts                            M05: Topological Extraction step
│   │   │   └── __tests__/                          Skeleton endpoints, bifurcations
│   │   │       └── extractTopology.test.ts         dominantOrientation, skeletonDensity
│   │   │
│   │   └── module07/             ⬜ TODO        §7  — computeSimHash64()
│   │       ├── index.ts                            SPH-64: Identity Hashing step
│   │       │                                       Projection matrix 64×128 (PUBLIC, cached)
│   │       │                                       hammingDistance64()
│   │       └── __tests__/
│   │           └── computeSimHash64.test.ts        TC-SPH64-01..04 bắt buộc
│   │
│   │
│   ├── fingerprinter/                         ══ ORCHESTRATION LAYER ══
│   │   ├── index.ts              ⬜ TODO        §9  — SurfaceFingerprinter<T extends DomainConfig>
│   │   │                                           Bước 1→2→3: Normalize→Topology→Hash
│   │   │                                           aggregateCells() 8×8 grid
│   │   │                                           TC-DOMAIN-01,02,03 bắt buộc
│   │   └── __tests__/
│   │       └── surface-fingerprinter.test.ts
│   │
│   │
│   ├── instrument/                            ══ INSTRUMENT VALIDATION ══
│   │   ├── index.ts              ⬜ TODO        §11 — InstrumentLog interface
│   │   │                                           validateInstrumentLog()
│   │   │                                           Q-09,10,13,14 compliance
│   │   │                                           uvSourceNm: undefined check BEFORE > 240
│   │   │                                           getAdaptiveWindowSize()
│   │   └── __tests__/
│   │       └── instrument.test.ts                  TC-UV-01, TC-UV-02 bắt buộc
│   │
│   │
│   ├── spectroscopy/                          ══ SPECTROSCOPY + HASHING ══
│   │   ├── hashes.ts             ⬜ TODO        §12 — buildSpectralHash()  (Raman + FTIR + PL)
│   │   │                                           buildInclusionHash() (constellation polar)
│   │   │                                           PL background @ 810nm (NOT 720nm)
│   │   │                                           Q-03,04,05,06,07,08 compliance
│   │   │                                           TC-BG-01 bắt buộc
│   │   │
│   │   ├── detector.ts           ⬜ TODO        §14 helpers — findPLPeak()
│   │   │                                           findFTIRPeak()
│   │   │                                           checkMoissanite() (796 AND 972 cm⁻¹)
│   │   │                                           detectMetallicInclusions()
│   │   │                                           detectSectorZoning()
│   │   │                                           analyzeFTIRNitrogen()
│   │   │                                           verifyPlateletsAuthenticity()
│   │   │                                           detectGrowthSectorBoundaries()
│   │   │
│   │   └── __tests__/
│   │       ├── hashes.test.ts                      TC-GEM-01..07 bắt buộc
│   │       └── detector.test.ts
│   │
│   │
│   ├── identity/                              ══ SECURITY + CRYPTO ══
│   │   ├── index.ts              ⬜ TODO        §13 — generateStoneSalt() (CSPRNG 256-bit)
│   │   │                                           buildCombinedId() (HMAC-SHA256, NOT XOR)
│   │   │                                           computeBlockchainCommitment()
│   │   │                                           DiamondFacetSignature interface
│   │   │                                           verifyWithVersionCheck()
│   │   │                                           Q-17,21 compliance | HR-7 compliance
│   │   └── __tests__/
│   │       └── identity.test.ts                    TC-HMAC-01, TC-HMAC-02 bắt buộc
│   │
│   │
│   ├── decision/                              ══ TẦNG 3: AI Abstraction (Điều 3) ══
│   │   │                                         KHÔNG import bất kỳ thứ gì từ pipeline
│   │   │                                         Chỉ nhận FeatureBundle → output
│   │   │
│   │   ├── diamond/
│   │   │   ├── index.ts          ⬜ TODO        §14 — DiamondDecisionEngine
│   │   │   │                                       implements DecisionEngine<DiamondDomainData, SyntheticResult>
│   │   │   │                                       Phase 1: collect-all-evidence (no early return)
│   │   │   │                                       Phase 2: classify by priority order
│   │   │   │                                       SyntheticResult: natural|CVD|HPHT|natural_treated|...
│   │   │   │                                       TC-DEC-01..05 bắt buộc
│   │   │   └── __tests__/
│   │   │       └── diamond-decision.test.ts        HR-8 regression: GR1 → 'natural_treated' NOT 'HPHT'
│   │   │
│   │   └── mock/
│   │       └── index.ts          ⬜ TODO        —   MockDecisionEngine (stub)
│   │                                               Dùng cho swap test K3 (Điều 3 verify)
│   │                                               WoodDecisionEngine stub (TC-DOMAIN-02)
│   │
│   │
│   ├── enrollment/                            ══ ENROLLMENT ORCHESTRATION ══
│   │   ├── index.ts              ⬜ TODO        §15 — MultiLayerDiamondFingerprint interface
│   │   │                                           enrollDiamond() — kết nối pipeline + decision
│   │   │                                           INDEPENDENCE_CAVEAT constant
│   │   │                                           drift_spec { status: 'ESTIMATE_UNVALIDATED' }
│   │   └── __tests__/
│   │       └── enrollment.test.ts
│   │
│   │
│   ├── legal/                                 ══ LEGAL COMPLIANCE (Group H) ══
│   │   ├── index.ts              ⬜ TODO        §16 — CIBJO_LABELS mapping table
│   │   │                                           validateOutputLabel()
│   │   │                                           FTC compliance: NOT "synthetic", NOT "genuine"
│   │   │                                           Q-22,24 compliance
│   │   └── __tests__/
│   │       └── legal.test.ts
│   │
│   │
│   ├── security/                              ══ SECURITY METRICS (A9) ══
│   │   ├── far-calculator.ts     ⬜ TODO        §19 — theoreticalFAR()
│   │   │                                           logFactorial() table (NOT Stirling for n≤64)
│   │   │                                           LOG_FACT_TABLE: Float64Array pre-computed
│   │   │
│   │   ├── metrics-report.ts     ⬜ TODO        —   SecurityMetricsReport interface
│   │   │                                           measurement_status: 'pending'|'theoretical'|'measured'
│   │   │                                           GATE_EMPIRICAL_BASIC (n≥100)
│   │   │                                           GATE_COMMERCIAL_FAR  (n≥500)
│   │   └── __tests__/
│   │       └── security.test.ts                    logFactorial(1) === 0.0 EXACTLY (Stirling=−0.081)
│   │
│   │
│   ├── gates/                                 ══ COMMERCIAL LAUNCH GATES ══
│   │   └── index.ts              ⬜ TODO        §17 — LaunchGates interface
│   │                                               canDeployCommercially()
│   │                                               CURRENT_GATES (tất cả 'NOT_TESTED')
│   │                                               Q-28 compliance
│   │
│   │
│   ├── registration/                          ══ FACET REGISTRATION (GAP-01) ══
│   │   ├── index.ts              ⬜ TODO        §18 — registerFacet() — STUB, throws by design
│   │   │                                           FacetRegistrationError class
│   │   │                                           RegistrationResult interface
│   │   │                                           🚨 PRODUCTION BLOCKER
│   │   │                                           MVP: Otsu→convex hull→PCA→canonical_image
│   │   └── __tests__/
│   │       └── registration.test.ts                Verify stub throws FacetRegistrationError
│   │
│   │
│   └── gaps/                                  ══ KNOWN GAPS REGISTRY ══
│       └── index.ts              ⬜ TODO        §20 — KNOWN_GAPS (GAP-01..GAP-12)
│                                               §21 — V14_CHECKLIST (Q-01..Q-29, C-01..C-10)
│
│
├── tests/                                     ══ INTEGRATION + ADVERSARIAL ══
│   │
│   ├── adversarial/
│   │   └── adv-suite.test.ts     ⬜ TODO        ADV-01..ADV-12 (từ WCS A6 + D2)
│   │                                           ADV-GEM-01 (re-polish simulation)
│   │                                           ADV-GEM-02 (lighting ±30°)
│   │
│   ├── integration/
│   │   └── full-pipeline.test.ts ⬜ TODO        Boot → SurfaceFingerprinter → Decision → Enroll
│   │                                           DiamondConfig, WoodConfig, PaperConfig đều pass
│   │                                           Verify: swap DecisionEngine = 0 pipeline changes
│   │
│   └── ci/
│       └── constitution-check.test.ts ⬜ TODO   Automated HR-10 grep
│                                               madge circular dependency = 0
│                                               tsc --strict exit code 0
│
│
├── benchmarks/
│   └── pipeline-bench.ts         ⬜ TODO        npm run benchmark
│                                               Output: throughput MPixel/s, RAM delta MB
│                                               Pool stats print (slots in use)
│                                               PASS/FAIL per B1.1, B1.2, B1.3 targets
│
│
├── scripts/
│   └── ci-checks.sh              ⬜ TODO        grep "new Float32Array" hot-path → exit 1 if found
│                                               grep "Math\.pow" src/ → exit 1 if found
│                                               npx madge --circular src/ → exit 1 if circular
│                                               tsc --strict --noEmit → exit 1 if errors
│
│
├── package.json                               engines: { node: ">=18" }
│                                              scripts: start, test, benchmark, ci-check
│
├── tsconfig.json                              strict: true, noEmit: false
│                                              target: ES2022, module: Node16
│
├── jest.config.ts                             testMatch: **/__tests__/**/*.test.ts
│                                              collectCoverageFrom: src/**/*.ts
│
├── .eslintrc.js                               extends: airbnb-typescript
│                                              no-restricted-syntax: no for-of, no forEach
│
├── .prettierrc
│
└── README.md                                  EngineInitializer.boot() example REQUIRED (E1.4)
                                               Setup < 15 phút
                                               Known Gaps section (GAP-01..GAP-12)
```
📊 PROGRESS DASHBOARD

```plaintext
TẦNG 1 — CORE PIPELINE                    TẦNG 3 — DECISION
├── constants.ts        ✅                 ├── decision/diamond/    ⬜
├── types.ts            ✅                 ├── decision/mock/       ⬜
├── buffer-pool.ts      ✅                 └── enrollment/          ⬜
├── SATBuilder.ts       ✅
├── domain-config.ts    ⬜ ← NEXT          SECURITY + LEGAL
├── telemetry.ts        ⬜ ← NEXT          ├── identity/            ⬜
├── module03/           🔄 in progress     ├── legal/               ⬜
├── module05/           ⬜                 ├── security/            ⬜
└── module07/           ⬜                 └── gates/               ⬜

ORCHESTRATION                              INFRASTRUCTURE
└── fingerprinter/      ⬜                 ├── registration/ (stub) ⬜
                                           ├── gaps/                ⬜
SPECTROSCOPY                               ├── tests/adversarial/   ⬜
├── hashes.ts           ⬜                 ├── benchmarks/          ⬜
└── detector.ts         ⬜                 └── scripts/ci-checks    ⬜

Hoàn thành: 4/23 files core  │  Sprint 1 target: 10/23
```
🗓️ MAPPING VÀO 4 SPRINTS CỦA WCS

Sprint	Tuần	Files cần xong	Target Score
S1	1–2	domain-config, telemetry, module03, module05, module07, fingerprinter	Core 75–82
S2	3–4	identity, security, instrument, spectroscopy/hashes, + full test suite 75 TC	Core 85–90
S3	5–8	spectroscopy/detector, decision/diamond, enrollment, legal	Core 90–95 + Gemology 18–22
S4	9–14	registration (GAP-01 MVP), gates, empirical FAR data, legal full	Core 95+

