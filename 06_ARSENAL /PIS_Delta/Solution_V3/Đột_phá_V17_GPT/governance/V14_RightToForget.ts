// governance/V14_RightToForget.ts
export function forget(dataStore: Map<string, any>, id: string) {
  dataStore.delete(id);
}
