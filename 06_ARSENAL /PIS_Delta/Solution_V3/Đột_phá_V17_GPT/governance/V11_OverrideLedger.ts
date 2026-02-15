// governance/V11_OverrideLedger.ts
export class OverrideLedger {
  private log: any[] = [];
  record(entry: any) {
    this.log.push({ ...entry, time: Date.now() });
  }
}
