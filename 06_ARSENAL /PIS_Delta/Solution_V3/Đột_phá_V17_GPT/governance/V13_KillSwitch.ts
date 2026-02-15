// governance/V13_KillSwitch.ts
export function killIfUncertain(confidence: number) {
  if (confidence < 0.3) {
    throw new Error('SYSTEM_HALTED_LOW_CONFIDENCE');
  }
}
