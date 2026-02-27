```plaintext
DELTAENGINE_V3_SYSTEM/
├── src/
│   └── core/
│       ├── feature_detect/         <-- NHÓM CẢM BIẾN (Mắt nhìn)
│       │   ├── rotated_hybrid.ts   [Đã có - v5.1]
│       │   ├── hcd.ts              [Đã có code - Chờ nạp] (Vàng 10)
│       │   └── integral_base.ts    [Đã có]
│       │
│       ├── inference/              <-- NHÓM SUY DIỄN (Tư duy)
│       │   └── samso/              [Đang di chuyển vào] (Vàng 7+)
│       │       ├── samso.ts
│       │       ├── poincareindex.ts
│       │       └── singularity.ts
│       │
│       ├── geometry/               <-- NHÓM HÌNH HỌC (Uốn nắn)
│       │   ├── atf_geo.ts          [Dự kiến] (Vàng 10)
│       │   ├── epsg.ts             [Dự kiến] (Vàng 9)
│       │   └── arw.ts              [Dự kiến] (Vàng 10)
│       │
│       └── infrastructure/         <-- NHÓM HẠ TẦNG (Cầu nối)
│           ├── tensor_bridge.ts    [Đã có]
│           └── types.ts            [Đã có]
│
├── test/
│   └── unit/
│       ├── feature_detect/
│       │   └── rotated_hybrid.test.ts [Đã có - 128 tests]
│       │
│       ├── inference/
│       │   └── samso.test.ts       [Đang di chuyển vào]
│       │
│       └── geometry/
│           └── atf_geo.test.ts     [Dự kiến]
│
├── tsconfig.json                   [Đã có - Chuẩn hóa]
└── package.json                    [Đã có - Jest/TS]
```
