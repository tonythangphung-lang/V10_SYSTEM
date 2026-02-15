// governance/V12_BiasFirewall.ts
export function preventBias(mapping: string) {
  if (mapping.includes('score->person')) {
    throw new Error('BIAS_FIREWALL_TRIGGERED');
  }
}
