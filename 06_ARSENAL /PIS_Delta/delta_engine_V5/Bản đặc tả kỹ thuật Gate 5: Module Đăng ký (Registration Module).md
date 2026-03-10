━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DELTAENGINE v14 — GATE 5: REGISTRATION MODULE
Master Prompt v15.0 | Kế thừa từ Gate 4B (194 TC PASS)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

═══════════════════════════════════════════════════════
PHẦN 0 — BASELINE ĐÃ LOCK (KHÔNG ĐƯỢC CHẠM VÀO)
═══════════════════════════════════════════════════════

Các file sau đã LOCKED — không sửa dù chỉ 1 dòng:

  src/core/constants.ts
  src/core/domain-config.ts
  src/core/buffer-pool.ts
  src/core/SATBuilder.ts
  src/core/module03/index.ts
  src/core/module05/index.ts
  src/core/module07/index.ts
  src/fingerprinter/index.ts          ← 58 TC PASS
  src/instrument/index.ts
  src/identity/index.ts
  src/spectroscopy/hashes.ts
  src/spectroscopy/detector.ts
  src/decision/diamond/index.ts       ← 14 TC PASS
  src/legal/index.ts                  ← 10 TC PASS
  src/security/index.ts               ← 20 TC PASS
  src/enrollment/index.ts             ← 18 TC PASS
  src/gates/index.ts                  ← 13 TC PASS
  src/gaps/index.ts                   ← 17 TC PASS

Tổng baseline: 194 TC PASS · tsc 0 errors · eslint 0 errors

═══════════════════════════════════════════════════════
PHẦN 1 — ESLINT CLEAN CODE (BẮT BUỘC TỪ ĐẦU)
═══════════════════════════════════════════════════════

⚠️ Project vừa trải qua 1 lần dọn rác lint tốn thời gian.
   Gate 5 trở đi: code mới phải CLEAN ngay khi viết.
   Không có "sửa sau", không có "để lại warning".

QUY TẮC TUYỆT ĐỐI — VI PHẠM = TỪ CHỐI MERGE:

RULE 1 — KHÔNG dùng `any` trần:
  ✗ const x: any = foo();
  ✗ const x = foo() as any;
  ✓ const x: unknown = foo();          // rồi narrow type
  ✓ const x = foo() as SpecificType;   // nếu biết chắc type

  EXCEPTION hợp lệ duy nhất:
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    // REASON: <giải thích cụ thể tại sao cần any ở đây>
    const workaround = legacy as any;
    → Phải có REASON. Không có reason = không hợp lệ.

RULE 2 — KHÔNG dùng namespace:
  ✗ export namespace Foo { export function bar() {} }
  ✓ export function bar() {}  // export trực tiếp
  ✓ // group liên quan bằng file riêng, không phải namespace

RULE 3 — KHÔNG có unused variable/import:
  ✗ import { Foo, Bar } from './types';  // Bar không dùng
  ✓ import { Foo }      from './types';

  EXCEPTION: parameter intentionally unused → prefix _
  ✓ function stub(_req: Request, _id: string): void {}
  → _ prefix = "tôi biết nó unused, đó là intentional stub"

RULE 4 — KHÔNG có unused catch variable:
  ✗ try { ... } catch (e) { throw new Error('failed'); }
  ✓ try { ... } catch { throw new Error('failed'); }
  ✓ try { ... } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : String(e);
      throw new Error(`failed: ${msg}`);
    }

RULE 5 — Import type-only phải dùng `import type`:
  ✗ import { SomeInterface } from './types';  // nếu chỉ dùng làm type
  ✓ import type { SomeInterface } from './types';

RULE 6 — Mỗi file phải pass TRƯỚC KHI commit:
  npx tsc --strict --noEmit
  npx eslint "src/registration/**/*.ts"
  → Cả 2 phải ra 0 errors, 0 warnings

═══════════════════════════════════════════════════════
PHẦN 2 — NHIỆM VỤ GATE 5: REGISTRATION MODULE
═══════════════════════════════════════════════════════

Tạo 2 files mới:
  src/registration/index.ts           ← implementation
  src/registration/__tests__/registration.test.ts  ← 15+ TC

File đã tồn tại (stub từ Gate 4A):
  src/registration/facet.ts           ← GIỮ NGUYÊN, không sửa

─── SPEC: src/registration/index.ts ────────────────────

Interface đầu vào:

  import type { MultiLayerDiamondFingerprint }
    from '../enrollment';
  import type { Decision, DecisionInput }
    from '../decision/types';
  import type { SyntheticResult }
    from '../decision/diamond';

  export interface RegistrationRequest {
    fingerprint   : MultiLayerDiamondFingerprint;
    decision      : Decision<SyntheticResult>;
    labId         : string;
    operatorId    : string;
    registeredAt  : string;   // ISO 8601
  }

  export interface RegistrationResult {
    readonly registrationId : string;   // 64-char hex
    readonly status         : 'registered' | 'pending_review' | 'rejected';
    readonly blockers       : readonly string[];
    readonly warnings       : readonly string[];
    readonly registeredAt   : string;
    readonly fingerprint    : MultiLayerDiamondFingerprint;
  }

  export interface RegistrationEngine {
    register(req: RegistrationRequest): RegistrationResult;
  }

Class cần implement:

  export class DiamondRegistrationEngine
    implements RegistrationEngine
  {
    readonly engineName    = 'DiamondRegistrationEngine';
    readonly engineVersion = 'v14.0-stub';

    register(req: RegistrationRequest): RegistrationResult
  }

Logic phân loại status:

  'rejected' khi:
    - decision.output.type === 'undetermined'
    - decision.output.type === 'moissanite'
    - decision.confidence < 0.3
    - fingerprint.hashVersion !== 'SH64v1'

  'pending_review' khi:
    - decision.humanReview === true
    - decision.confidence < 0.75
    - GAP-01 chưa resolved (canRegisterCommercially().allowed === false)

  'registered' khi:
    - Không có blockers và không cần human review
    - confidence >= 0.75
    - hashVersion === 'SH64v1'

  registrationId:
    HMAC-SHA256(
      key  = fingerprint.stoneSalt,    // ← NOT logged
      data = fingerprint.combinedId + '\x00' + req.registeredAt
    )
    → 64-char hex

  ⚠️ INV-REG-1: stoneSalt KHÔNG được xuất hiện trong
    RegistrationResult hay bất kỳ log nào.
    stoneSalt chỉ dùng làm HMAC key, không lưu.

  ⚠️ INV-REG-2: status='registered' CHỈ khi tất cả
    điều kiện pass. Không có "gần pass".

  ⚠️ GAP-01 BLOCKER: canRegisterCommercially() hiện
    trả về { allowed: false }. Status='registered'
    sẽ không bao giờ xảy ra cho đến khi GAP-01 resolved.
    → Mọi registration hiện tại phải ra 'pending_review'
       hoặc 'rejected', không bao giờ 'registered'.

─── SPEC: registration.test.ts (15 TC tối thiểu) ───────

  TC-REG-00: engineName và engineVersion defined
  TC-REG-01: valid fingerprint + high-confidence
             → status = 'pending_review' (GAP-01 blocker)
  TC-REG-02: undetermined decision → status = 'rejected'
  TC-REG-03: moissanite → status = 'rejected'
  TC-REG-04: confidence < 0.3 → status = 'rejected'
  TC-REG-05: humanReview = true → status = 'pending_review'
  TC-REG-06: hashVersion ≠ 'SH64v1' → status = 'rejected'
  TC-REG-07: registrationId là 64-char hex
  TC-REG-08: registrationId deterministic
             (same inputs → same id)
  TC-REG-09: registrationId thay đổi khi
             combinedId thay đổi
  TC-REG-10: result là Object.freeze — immutable
  TC-REG-11: INV-REG-1 — stoneSalt không có
             trong result object
  TC-REG-12: INV-REG-2 — GAP-01 blocker hiện tại
             → không bao giờ ra 'registered'
  TC-REG-13: blockers[] có entry khi GAP-01 unresolved
  TC-REG-14: registeredAt pass-through từ request

─── KIẾN TRÚC BẮT BUỘC ─────────────────────────────────

  Điều 3 ✅: registration/index.ts KHÔNG import:
    computeStructureTensor, SurfaceFingerprinter,
    extractTopology, computeSimHash64, Nexus05BufferPool
    
  Import được phép:
    import { canRegisterCommercially } from '../gates';
    import { buildCombinedId, verifyCombinedId }
      from '../identity';
    import type { ... } from '../enrollment';
    import type { ... } from '../decision/types';
    import type { ... } from '../decision/diamond';
    import * as crypto from 'node:crypto';

═══════════════════════════════════════════════════════
PHẦN 3 — QUY TRÌNH VERIFY BẮT BUỘC
═══════════════════════════════════════════════════════

Sau khi viết xong, chạy THEO THỨ TỰ:

  1. npx tsc --project tsconfig.json --strict --noEmit
     → Phải ra: (no output = 0 errors) ✅

  2. npx eslint "src/registration/**/*.ts"
     → Phải ra: 0 errors, 0 warnings ✅

  3. npx jest src/registration/__tests__/registration.test.ts --verbose
     → Phải ra: 15+ passed, 0 failed ✅

  4. npm test -- --forceExit
     → Phải ra: 194 + 15 = 209+ passed, 0 failed ✅

NẾU bất kỳ bước nào fail:
  → DỪNG, báo cáo lỗi, KHÔNG tiếp tục
  → KHÔNG sửa test để match output sai
  → KHÔNG hạ threshold để pass

═══════════════════════════════════════════════════════
PHẦN 4 — CHECKLIST CUỐI CÙNG TRƯỚC KHI BÁO CÁO
═══════════════════════════════════════════════════════

  □ tsc --strict --noEmit = 0 errors
  □ eslint src/registration = 0 errors, 0 warnings
  □ registration.test.ts = 15+ TC, 0 failed
  □ npm test toàn bộ = 209+ TC, 0 failed
  □ Không import nào từ pipeline core (Điều 3)
  □ stoneSalt không xuất hiện trong RegistrationResult
  □ GAP-01 blocker được document rõ trong code
  □ Mọi any đều có eslint-disable + REASON comment
  □ Mọi unused param đều có prefix _

BÁO CÁO FORMAT:
  tsc:      0 errors ✅
  eslint:   0 errors, 0 warnings ✅
  TC mới:   [N] passed, 0 failed ✅
  Tổng TC:  [194+N] passed, 0 failed ✅
  GAP-01:   still blocking (expected) ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
