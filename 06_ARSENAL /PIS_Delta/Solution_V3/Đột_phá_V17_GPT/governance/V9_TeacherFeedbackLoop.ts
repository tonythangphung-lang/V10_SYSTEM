// governance/V9_TeacherFeedbackLoop.ts
export type TeacherDecision = 'ACCEPT' | 'REJECT' | 'ADJUST';

export function requireTeacherApproval(decision: TeacherDecision) {
  if (decision === 'REJECT') {
    throw new Error('AI_DECISION_REJECTED_BY_HUMAN');
  }
}
