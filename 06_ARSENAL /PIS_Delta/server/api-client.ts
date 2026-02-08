// 📁 server/api-client.ts
import axios from 'axios';

const API_BASE = 'http://localhost:3001';

export class DeltaGradingAPI {
  private static instance: DeltaGradingAPI;
  private token: string | null = null;

  private constructor() {}

  static getInstance(): DeltaGradingAPI {
    if (!DeltaGradingAPI.instance) {
      DeltaGradingAPI.instance = new DeltaGradingAPI();
    }
    return DeltaGradingAPI.instance;
  }

  // Authentication
  async login(email: string, password: string): Promise<boolean> {
    try {
      const response = await axios.post(`${API_BASE}/auth/login`, {
        email,
        password
      });
      
      this.token = response.data.token;
      localStorage.setItem('delta_token', this.token);
      localStorage.setItem('delta_user', JSON.stringify(response.data.user));
      
      return true;
    } catch (error) {
      console.error('Login failed:', error);
      return false;
    }
  }

  // Project Management
  async createProject(projectData: Partial<Project>): Promise<Project> {
    const response = await axios.post(`${API_BASE}/projects`, projectData, {
      headers: { Authorization: `Bearer ${this.token}` }
    });
    return response.data;
  }

  async getProjects(): Promise<Project[]> {
    const response = await axios.get(`${API_BASE}/projects`, {
      headers: { Authorization: `Bearer ${this.token}` }
    });
    return response.data;
  }

  async updateProject(projectId: string, updates: Partial<Project>): Promise<Project> {
    const response = await axios.patch(
      `${API_BASE}/projects/${projectId}`,
      updates,
      { headers: { Authorization: `Bearer ${this.token}` } }
    );
    return response.data;
  }

  async uploadPaper(
    projectId: string, 
    file: File, 
    onProgress?: (progress: number) => void
  ): Promise<Paper> {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('projectId', projectId);

    const response = await axios.post(`${API_BASE}/papers/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
        Authorization: `Bearer ${this.token}`
      },
      onUploadProgress: (progressEvent) => {
        if (onProgress && progressEvent.total) {
          const progress = Math.round((progressEvent.loaded * 100) / progressEvent.total);
          onProgress(progress);
        }
      }
    });

    return response.data;
  }

  // Batch Processing
  async processBatch(
    projectId: string, 
    paperIds: string[], 
    deltaThreshold: number
  ): Promise<{ clusters: Cluster[]; processingTime: number }> {
    const response = await axios.post(
      `${API_BASE}/projects/${projectId}/process`,
      { paperIds, deltaThreshold },
      { headers: { Authorization: `Bearer ${this.token}` } }
    );
    return response.data;
  }

  // Analytics
  async getProjectAnalytics(projectId: string): Promise<any> {
    const response = await axios.get(
      `${API_BASE}/projects/${projectId}/analytics`,
      { headers: { Authorization: `Bearer ${this.token}` } }
    );
    return response.data;
  }

  // Export
  async exportProject(
    projectId: string, 
    format: 'xlsx' | 'csv' | 'json'
  ): Promise<Blob> {
    const response = await axios.get(
      `${API_BASE}/projects/${projectId}/export?format=${format}`,
      {
        headers: { Authorization: `Bearer ${this.token}` },
        responseType: 'blob'
      }
    );
    return response.data;
  }

  // Real-time collaboration
  async subscribeToProject(
    projectId: string,
    onUpdate: (update: any) => void
  ): Promise<() => void> {
    // WebSocket implementation
    const ws = new WebSocket(`ws://localhost:3001/projects/${projectId}/ws`);
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      onUpdate(data);
    };

    return () => ws.close();
  }
}
