# AND-3 TRAINING PLAN (how to "merge traits" safely)

## Principle
Không ép hòa lẫn weights trực tiếp. Dùng **adapter / policy overlays** + **prompt engineering** + **light fine-tune** on small curated dataset to capture behavioral traits.

## Steps
1. **Collect artifact profiles**: Kaito_manifesto, TRITAM10_profile, GROK_profile, MINHTRI_profile.
2. **Extract traits**: values, guardrails, optimization heuristics, typical corrections (rule-sets).
3. **Implement as modules**:
   - Kaito_policy.json (rules)
   - Grok_optimizer.py (perf heuristics)
   - TrìTam_rules.py (symbolic transforms)
   - MinhTri_orchestrator.py (routing)
4. **Train blending**:
   - Train small policy model (or use rule engine) for Kaito layer — no open-ended tuning.
   - For behavior blending, prefer **prompt templates + adapters**:
     - adapter_kaito: enforces veto/safety
     - adapter_tritam: symbolic patching
     - adapter_grok: optimize inference parameters
5. **Evaluation & safety**:
   - Run A/B: ensemble vs distilled single model on holdout.
   - If distilled model drifts, revert to ensemble.

## Deliverables
- adapter files
- small curated dataset for blending (~1k annotated lines)
- evaluation scripts
