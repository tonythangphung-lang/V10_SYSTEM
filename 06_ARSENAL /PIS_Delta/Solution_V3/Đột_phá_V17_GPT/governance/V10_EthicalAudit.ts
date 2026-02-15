// governance/V10_EthicalAudit.ts
export function assertEthical(action: string) {
  const forbidden = ['AUTO_PUNISH', 'AUTO_GRADE'];
  if (forbidden.includes(action)) {
    throw new Error('ETHICAL_VIOLATION');
  }
}
