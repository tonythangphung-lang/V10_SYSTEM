// 📁 server/db.schema.ts
export interface Teacher {
  id: string;
  email: string;
  name: string;
  school: string;
  createdAt: string;
  lastLogin: string;
}

export interface Project {
  id: string;
  teacherId: string;
  name: string;
  description?: string;
  papers: Paper[];
  clusters: Cluster[];
  studentNames: Record<string, string>;
  deltaThreshold: number;
  metricsWeights: Record<string, number>;
  createdAt: string;
  updatedAt: string;
  isPublic: boolean;
  tags: string[];
}

export interface Paper {
  id: string;
  projectId: string;
  fileName: string;
  originalUrl: string;
  thumbnailUrl: string;
  metrics: PaperMetrics;
  uploadedAt: string;
  fileSize: number;
}

export interface Cluster {
  id: string;
  projectId: string;
  anchorPaperId: string;
  paperIds: string[];
  deltaStats: {
    avg: number;
    min: number;
    max: number;
    stdDev: number;
  };
  suggestedName: string;
  assignedName?: string;
  createdAt: string;
}
