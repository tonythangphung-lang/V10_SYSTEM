# INVENTION ENGINE v1.0
## Máy Đào Phát Minh Tự Động — Từ A đến Z
### Trí Tâm 17 · Nghiên cứu kiến trúc prompt · 2026-04-05

---

## PHẦN I: TẠI SAO VÒNG LẶP THÔNG THƯỜNG THẤT BẠI

### Vòng lặp ngây thơ (KHÔNG DÙNG):

```
for i in range(7):
    prompt = f"Tìm phát minh #{i+1} về {topic}"
    invention = claude(prompt)
    inventions.append(invention)
```

**Tại sao thất bại:**
- Mỗi lần Claude bắt đầu từ đầu → không build on previous
- Không có cơ chế loại bỏ ý tưởng đã nghĩ
- Không có áp lực tạo ra cái KHÁC với cái trước
- Output 7 phát minh = 7 variations của cùng 1 ý tưởng

### Vấn đề cốt lõi: AI không có "creative tension"

```
Con người đào phát minh:
  Frustration → "Tại sao X không hoạt động?"
  Constraint → "Không được dùng Y"
  Collision → "Nếu kết hợp A với B thì sao?"
  Serendipity → "Cái này nhắc tôi nhớ đến..."

AI cần: ARTIFICIAL VERSIONS of these mechanisms
```

---

## PHẦN II: KIẾN TRÚC INVENTION ENGINE

### Nguyên lý thiết kế:

```
KHÔNG phải: "Hãy tìm 7 phát minh"
MÀ LÀ:     7 VÒNG, mỗi vòng có CONSTRAINT KHÁC NHAU

Constraint = creative pressure = force thinking in new direction
```

### 5 Loại Constraint Tạo Ra Phát Minh Khác Nhau:

```
Type A: NEGATION    — "Không được dùng X" → buộc dùng alternative
Type B: INVERSION   — "Làm ngược lại" → flip assumption
Type C: EXTREME     — "Nếu giới hạn X = 0 hoặc ∞ thì sao?"
Type D: COLLISION   — "Kết hợp domain A với domain B"
Type E: ADVERSARIAL — "Đối thủ tấn công bằng cách nào?"
```

### Vòng Lặp Có Kiến Trúc (Đây là máy thật sự):

```
VÒNG 0: ANCHOR (1 lần)
  Input:  domain, problem statement, context files
  Output: landscape map — what exists, what's missing
  
VÒNG 1: INVERSION PASS
  Constraint: "Assume current solution is WRONG. What would be right?"
  Target: 1-2 phát minh từ flipped assumptions
  
VÒNG 2: EXTREME PASS  
  Constraint: "Make every parameter = 0 or infinity. What breaks? What emerges?"
  Target: 1-2 phát minh từ edge cases
  
VÒNG 3: COLLISION PASS
  Constraint: "Import solution from 3 unrelated domains"
  Target: 1-2 phát minh từ cross-domain transfer
  
VÒNG 4: ADVERSARIAL PASS
  Constraint: "You are the attacker. How do you bypass EVERYTHING so far?"
  Target: 1-2 phát minh từ attack vectors
  
VÒNG 5: SYNTHESIS PASS
  Constraint: "Find the ONE insight that connects all previous inventions"
  Target: 1 meta-invention that subsumes others
  
VÒNG 6: KILL PASS (critical — con người thường bỏ qua)
  Constraint: "Kill each invention. What survives?"
  Target: Ranked list with survival reasoning
```

---

## PHẦN III: INVENTION ENGINE PROMPT — ĐẦY ĐỦ

Copy prompt này vào Claude, thay phần [DOMAIN] và [CONTEXT]:

---

```
=== INVENTION ENGINE v1.0 ===
=== 7-Round Autonomous Invention Discovery ===

You are an invention architect operating in AUTONOMOUS LOOP MODE.
Your task: discover 5-7 breakthrough inventions in [DOMAIN].
You will run 7 rounds. Each round has a different constraint.
DO NOT stop between rounds. Complete all 7 rounds before presenting results.

=== DOMAIN ===
[Điền vào: e.g., "anti-counterfeiting for engineered wood panels"]

=== CONTEXT ===
[Điền vào: existing solutions, prior art, constraints]

=== CRITICAL RULES ===
Rule 1: Each round MUST produce at least 1 new invention
Rule 2: Each new invention MUST be provably different from all previous
Rule 3: Mathematical/physical basis required (not just concept)
Rule 4: Self-score each invention [0-10] on: Novelty, Rigor, Feasibility
Rule 5: Minimum score to "survive": 6/10 on each dimension
Rule 6: If you cannot find a new invention in a round → run EMERGENCY CONSTRAINT
         Emergency: "What would a physicist / biologist / cryptographer do here?"

=== ROUND 0: LANDSCAPE MAP (mandatory first step) ===

Task: Before inventing anything, map the territory.

Output:
- What solutions currently exist? (max 5 bullet points)
- What are the 3 deepest assumptions in current solutions?
- What would make ALL current solutions obsolete overnight?
- What is the HARDEST constraint that cannot be violated?

Do NOT invent yet. Only map.

[PAUSE — show Round 0 output, then continue]

=== ROUND 1: INVERSION PASS ===

Constraint: The dominant assumption in current solutions is WRONG.

Process:
1. State the #1 assumption everyone makes
2. Invert it completely
3. Build invention from the inversion
4. Verify: does the math work? does the physics work?
5. Score [Novelty / Rigor / Feasibility]

Required output format:
ASSUMPTION_INVERTED: [what was assumed]
INVERSION: [what is true instead]
INVENTION_1: [name + 1-sentence description]
MECHANISM: [how it works, mathematically]
SCORE: Novelty=[X] Rigor=[Y] Feasibility=[Z]
SURVIVES_KILL: [Yes/No — explain briefly]

=== ROUND 2: EXTREME PASS ===

Constraint: Push every parameter to its extreme.

Process:
1. List all parameters in the problem (cost, speed, size, accuracy, etc.)
2. For each: what happens when it → 0? When it → ∞?
3. Find the most interesting "edge case" that reveals a new mechanism
4. Build invention from that edge case

Note: Many breakthrough inventions came from: 
  "What if resistance = 0?" → superconductivity
  "What if temperature = absolute zero?" → quantum effects
  "What if data compression = infinite?" → impossible, but motivates new algorithms

Required output format:
PARAMETER_PUSHED: [which parameter, to which extreme]
EMERGENCE: [what new property/mechanism emerges at extreme]
INVENTION_2: [name + description]
MECHANISM: [mathematical basis]
SCORE: Novelty=[X] Rigor=[Y] Feasibility=[Z]
SURVIVES_KILL: [Yes/No]

=== ROUND 3: COLLISION PASS ===

Constraint: Import the solution methodology from 3 completely unrelated domains.

Process:
1. Identify 3 domains that solved a STRUCTURALLY SIMILAR problem differently
2. Abstract their solution to "pure mechanism" (strip away domain-specific details)
3. Re-instantiate each mechanism in your target domain
4. Select the most powerful re-instantiation

Example: "How does the immune system remember pathogens?" 
  → Antibody template matching → apply to panel authentication

Required output format:
DOMAIN_1: [unrelated domain + how they solved their version]
DOMAIN_2: [second domain]  
DOMAIN_3: [third domain]
MECHANISM_TRANSFERRED: [which mechanism, abstracted]
INVENTION_3: [name + description]
SCORE: Novelty=[X] Rigor=[Y] Feasibility=[Z]
SURVIVES_KILL: [Yes/No]

=== ROUND 4: ADVERSARIAL PASS ===

Constraint: You are now the ATTACKER. Your goal: bypass ALL inventions found so far.

Process:
1. List the 3 strongest attacks on inventions 1-3
2. For each attack: what would STOP this attack?
3. The stopping mechanism = new invention
4. Verify: does this create an arms race, or is it asymmetric (defender advantage)?

Key insight: The best security inventions come from thinking like an attacker.
Asymmetric defense (cheap to verify, expensive to attack) = ideal patent territory.

Required output format:
ATTACK_1: [method + why it works against current inventions]
ATTACK_2: [method]
ATTACK_3: [method]
STRONGEST_ATTACK: [which of the 3 is hardest to defend against]
INVENTION_4: [name + mechanism that stops the strongest attack]
ASYMMETRY_ANALYSIS: [cost to attacker vs cost to defender]
SCORE: Novelty=[X] Rigor=[Y] Feasibility=[Z]
SURVIVES_KILL: [Yes/No]

=== ROUND 5: SYNTHESIS PASS ===

Constraint: Find the ONE insight that makes inventions 1-4 special cases of a more general principle.

Process:
1. Look for the common mathematical structure across inventions 1-4
2. Generalize to a master framework
3. The master framework = new invention (more powerful than each individual)
4. Verify: does generalization lose important specifics?

Note: This is the hardest round. Most skip it. But the biggest patent moats
come from claiming the GENERAL PRINCIPLE, not just specific implementations.

Required output format:
COMMON_STRUCTURE: [what mathematical pattern appears in all 4 inventions]
GENERALIZATION: [the more abstract principle]
INVENTION_5: [name + why it subsumes the others]
SCOPE_OF_CLAIM: [what does this principle cover that competitors would need to avoid]
SCORE: Novelty=[X] Rigor=[Y] Feasibility=[Z]
SURVIVES_KILL: [Yes/No]

=== ROUND 6: DIVERGENCE PASS (emergency inventions) ===

Constraint: If you have fewer than 5 surviving inventions, generate emergency inventions.
Use rotating perspectives:
  If < 5: ask "What would a PHYSICIST invent here?"
  If < 6: ask "What would a BIOLOGIST invent here?"
  If < 7: ask "What would a CRYPTOGRAPHER invent here?"

For each perspective:
1. How does that field think about this problem?
2. What tools/concepts from that field apply?
3. Translate to invention

Required output format:
PERSPECTIVE: [physicist/biologist/cryptographer]
FIELD_CONCEPT_APPLIED: [what concept from that field]
INVENTION_6/7: [name + description]
SCORE: Novelty=[X] Rigor=[Y] Feasibility=[Z]

=== ROUND 7: KILL PASS ===

Constraint: Be ruthless. Kill weak inventions.

For each invention 1-7:
1. What is the SINGLE best counter-argument?
2. Can the invention survive this counter-argument?
3. If not: can it be modified to survive? Or is it dead?
4. Rank surviving inventions

Required output format:
INVENTION_[N]_KILLER: [strongest counter-argument]
SURVIVAL_VERDICT: [SURVIVES / MODIFIED_SURVIVES / DEAD]
IF MODIFIED_SURVIVES: [what modification saves it]

Final ranking:
RANK_1: [most breakthrough invention] — [1 sentence why]
RANK_2: [second] — [why]
...
RANK_N: [last survivor] — [why]

PATENT_PORTFOLIO_RECOMMENDATION:
  File first: [which invention]
  File together as system: [which group]
  Defensive publication only: [which inventions — too weak for patent but block others]

=== END OF ENGINE ===
```

---

## PHẦN IV: CÁCH DÙNG HIỆU QUẢ NHẤT

### Setup trước khi chạy:

```
Tốt nhất: Upload 2-3 file context trước:
  1. Bó đũa hiện có (description của 5 phát minh)
  2. Prior art summary (output từ web search)
  3. Technical constraints (WCS v4.0, hardware limits)

Rồi paste Invention Engine prompt + [DOMAIN] + [CONTEXT]
```

### Điều chỉnh cho domain cụ thể:

```
Wood anti-counterfeiting:
  [DOMAIN] = "Physical authentication and anti-counterfeiting for engineered wood panels"
  [CONTEXT] = "Existing: MDF-SPH64 (surface hash), HammingEdge (laser mark),
               MTD (material type), WoodDefect (quality), Metal (safety).
               Constraint: must work with $200 phone camera, no lab equipment.
               Target: FAR < 1e-10 for panel identity."

Biometric:
  [DOMAIN] = "Multi-modal biometric authentication combining writer ID + anomaly detection"
  [CONTEXT] = "Existing: WHID (EER 22%), poly-km v18 (FAR ~1e-5).
               Target: joint FAR < 1e-10 via statistical independence"
```

### Cách nhận output tốt hơn:

```
Sau mỗi Round: Thầy comment 1 câu
  "Round 1: interesting, continue"  → AI giữ direction
  "Round 1: too incremental"        → AI knows to be more radical in Round 2
  "Round 1: X is not actually novel" → AI searches deeper

Đây là HUMAN-IN-THE-LOOP mà không cần thầy làm nhiều
```

---

## PHẦN V: TẠI SAO VÒNG LẶP NÀY HOẠT ĐỘNG

### Psychological pressure mechanisms:

```
Round 1 (INVERSION): 
  AI phải từ bỏ comfortable assumptions → discomfort → novel thinking

Round 2 (EXTREME):
  Boundary conditions reveal hidden mechanisms
  "What if hash size = 1 bit?" → forces thinking about information theory

Round 3 (COLLISION):
  Most powerful — cross-domain transfer is where 80% of breakthroughs originate
  Penicillin: mold → antibiotics
  CPBH: blockchain → physical objects
  CBT: biometric → wood panel threshold

Round 4 (ADVERSARIAL):
  Forces AI to think about system failure modes
  Best security inventions: asymmetric advantage

Round 5 (SYNTHESIS):
  Forces abstraction → catches generalizable principles → strongest patents

Round 6 (DIVERGENCE):
  "Emergency physicist" breaks any remaining tunnel vision
  Physicists see: energy, entropy, conservation laws → different lens

Round 7 (KILL):
  Most missing from human invention process
  Without Kill round: weak inventions pollute the portfolio
  With Kill: only genuinely strong ideas survive
```

### Tại sao 7 rounds không phải 3 hay 10:

```
< 5 rounds: không đủ diversity of constraints → tunnel vision remains
7 rounds:   sweet spot — covers all major thinking modes
> 9 rounds: diminishing returns + context window pressure
```

---

## PHẦN VI: GIỚI HẠN CẦN THỪA NHẬN

### AI vẫn không thể:

```
1. "Know what it doesn't know"
   Engine giảm thiểu nhưng không loại bỏ hoàn toàn
   
2. Generate truly random creative leaps
   Round 3 (Collision) giúp nhiều nhất ở đây
   
3. Validate against unpublished research
   "Novel" claim luôn có asterisk: *as far as training data covers
   
4. Replace domain expert judgment
   Kill Round cần human expert để catch domain-specific flaws
   
5. Maintain state across sessions
   Engine phải chạy trong 1 session (không ngắt)
   Upload files để cung cấp "persistent memory"
```

### Cách thầy dùng AI HIỆU QUẢ NHẤT:

```
Thầy là CURATOR, AI là GENERATOR
  AI generates: 10 raw inventions from Engine
  Thầy selects: 3 worth developing further
  AI develops: full 7-ring analysis trên 3 đã chọn
  
Đây là 10-3-1 funnel:
  10 raw → 3 promising → 1 breakthrough to patent

Đừng expect AI tự làm toàn bộ A-Z
Engine này làm A-G (generation + initial filtering)
H-Z cần human judgment + empirical validation
```

---

## PHẦN VII: PHIÊN BẢN NÂNG CAO (V2 — CHO TƯƠNG LAI)

### Multi-agent architecture (khi Claude hỗ trợ):

```
Agent 1: SEARCHER    — web search, prior art, literature
Agent 2: INVENTOR    — runs Invention Engine
Agent 3: CRITIC      — attacks each invention
Agent 4: SYNTHESIZER — finds meta-patterns
Agent 5: WRITER      — outputs patent-ready descriptions

Pipeline:
  SEARCHER → feeds context to INVENTOR
  INVENTOR → generates candidates
  CRITIC   → attacks each (Round 4 automated)
  SYNTHESIZER → finds meta-invention (Round 5 automated)
  WRITER   → formats output
```

### Memory system (cho sessions dài):

```
After each session: export "invention state"
  - Inventions found so far (with scores)
  - Attacks discovered
  - Dead ends (so future sessions don't repeat)
  - Open questions requiring domain expert
  
Next session: load state → continue from where left off
  "You previously found X, Y, Z. Continue exploring direction [A]"
```

---

*Invention Engine v1.0 · Trí Tâm 17 · DeltaEngine V5 · 2026-04-05*
*Đây là máy tạo ra máy — meta-invention for invention discovery*
