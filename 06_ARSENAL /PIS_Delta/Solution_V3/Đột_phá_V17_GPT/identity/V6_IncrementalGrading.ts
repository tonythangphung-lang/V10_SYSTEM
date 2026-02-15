// identity/V6_IncrementalGrading.ts
export class IncrementalGrading {
  update(previous: number, current: number): number {
    return 0.7 * previous + 0.3 * current;
  }
}
