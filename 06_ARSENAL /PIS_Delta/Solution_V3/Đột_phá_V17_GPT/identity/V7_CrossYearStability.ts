// identity/V7_CrossYearStability.ts
export class StabilityAnalyzer {
  compute(vectors: number[][]): number {
    // variance-based stability
    return 1 / (1 + this.variance(vectors));
  }
  private variance(v: number[][]): number {
    return v.flat().reduce((a,b)=>a+b,0) / v.length;
  }
}
