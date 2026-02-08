// 📁 utils/IndexedDBManager.ts
import { openDB, DBSchema, IDBPDatabase } from 'idb';

interface DeltaGradingDB extends DBSchema {
  projects: {
    key: string;
    value: {
      id: string;
      name: string;
      papers: any[];
      clusters: any[];
      lastSynced: Date;
      isSynced: boolean;
    };
    indexes: { 'by-last-synced': Date };
  };
  
  papers: {
    key: string;
    value: {
      id: string;
      projectId: string;
      blob: Blob;
      thumbnail: Blob;
      metrics: any;
      createdAt: Date;
    };
    indexes: { 'by-project': string };
  };
  
  cache: {
    key: string;
    value: {
      key: string;
      data: any;
      expiry: Date;
      lastAccessed: Date;
    };
    indexes: { 'by-expiry': Date };
  };
  
  analytics: {
    key: string;
    value: {
      id: string;
      type: string;
      data: any;
      timestamp: Date;
    };
  };
}

export class IndexedDBManager {
  private static instance: IndexedDBManager;
  private db: IDBPDatabase<DeltaGradingDB> | null = null;
  private readonly DB_NAME = 'DeltaGradingDB';
  private readonly DB_VERSION = 2;

  private constructor() {}

  static async getInstance(): Promise<IndexedDBManager> {
    if (!IndexedDBManager.instance) {
      IndexedDBManager.instance = new IndexedDBManager();
      await IndexedDB.instance.init();
    }
    return IndexedDBManager.instance;
  }

  async init(): Promise<void> {
    this.db = await openDB<DeltaGradingDB>(this.DB_NAME, this.DB_VERSION, {
      upgrade(db, oldVersion, newVersion) {
        // Version 1: Initial schema
        if (oldVersion < 1) {
          const projectStore = db.createObjectStore('projects', { keyPath: 'id' });
          projectStore.createIndex('by-last-synced', 'lastSynced');
          
          const paperStore = db.createObjectStore('papers', { keyPath: 'id' });
          paperStore.createIndex('by-project', 'projectId');
          
          const cacheStore = db.createObjectStore('cache', { keyPath: 'key' });
          cacheStore.createIndex('by-expiry', 'expiry');
          
          db.createObjectStore('analytics', { keyPath: 'id' });
        }
        
        // Version 2: Add thumbnail optimization
        if (oldVersion < 2) {
          // Migration code if needed
        }
      },
    });
  }

  // Project Management
  async saveProject(project: any): Promise<void> {
    if (!this.db) await this.init();
    
    const tx = this.db!.transaction('projects', 'readwrite');
    await tx.store.put({
      ...project,
      lastSynced: new Date(),
      isSynced: false
    });
    await tx.done;
  }

  async getProject(projectId: string): Promise<any | null> {
    if (!this.db) await this.init();
    return await this.db!.get('projects', projectId);
  }

  async getAllProjects(): Promise<any[]> {
    if (!this.db) await this.init();
    return await this.db!.getAll('projects');
  }

  // Paper Storage with Compression
  async storePaper(paper: {
    id: string;
    projectId: string;
    blob: Blob;
    metrics: any;
  }): Promise<void> {
    if (!this.db) await this.init();
    
    // Create thumbnail (reduced size for performance)
    const thumbnail = await this.createThumbnail(paper.blob);
    
    const tx = this.db!.transaction('papers', 'readwrite');
    await tx.store.put({
      ...paper,
      thumbnail,
      createdAt: new Date()
    });
    await tx.done;
  }

  async getPaper(paperId: string): Promise<any | null> {
    if (!this.db) await this.init();
    return await this.db!.get('papers', paperId);
  }

  async getProjectPapers(projectId: string): Promise<any[]> {
    if (!this.db) await this.init();
    const index = this.db!.transaction('papers').store.index('by-project');
    return await index.getAll(projectId);
  }

  // Cache Management
  async setCache(key: string, data: any, ttlMinutes: number = 60): Promise<void> {
    if (!this.db) await this.init();
    
    const tx = this.db!.transaction('cache', 'readwrite');
    await tx.store.put({
      key,
      data,
      lastAccessed: new Date(),
      expiry: new Date(Date.now() + ttlMinutes * 60 * 1000)
    });
    await tx.done;
  }

  async getCache<T>(key: string): Promise<T | null> {
    if (!this.db) await this.init();
    
    const item = await this.db!.get('cache', key);
    if (!item) return null;
    
    // Check expiry
    if (item.expiry < new Date()) {
      await this.db!.delete('cache', key);
      return null;
    }
    
    // Update last accessed
    item.lastAccessed = new Date();
    await this.db!.put('cache', item);
    
    return item.data as T;
  }

  async clearExpiredCache(): Promise<void> {
    if (!this.db) await this.init();
    
    const tx = this.db!.transaction('cache', 'readwrite');
    const index = tx.store.index('by-expiry');
    const cursor = await index.openCursor();
    
    const now = new Date();
    while (cursor) {
      if (cursor.value.expiry < now) {
        await cursor.delete();
      }
      await cursor.continue();
    }
    
    await tx.done;
  }

  // Analytics
  async logAnalytics(eventType: string, data: any): Promise<void> {
    if (!this.db) await this.init();
    
    const tx = this.db!.transaction('analytics', 'readwrite');
    await tx.store.put({
      id: `${eventType}_${Date.now()}`,
      type: eventType,
      data,
      timestamp: new Date()
    });
    await tx.done;
  }

  async getAnalytics(startDate: Date, endDate: Date): Promise<any[]> {
    if (!this.db) await this.init();
    
    const allAnalytics = await this.db!.getAll('analytics');
    return allAnalytics.filter(a => 
      a.timestamp >= startDate && a.timestamp <= endDate
    );
  }

  // Sync with Server
  async syncWithServer(): Promise<{ synced: number; failed: number }> {
    if (!this.db) await this.init();
    
    const projects = await this.getAllProjects();
    const unsyncedProjects = projects.filter(p => !p.isSynced);
    
    let synced = 0;
    let failed = 0;
    
    for (const project of unsyncedProjects) {
      try {
        // Upload to server
        // const api = DeltaGradingAPI.getInstance();
        // await api.updateProject(project.id, project);
        
        // Mark as synced
        project.isSynced = true;
        project.lastSynced = new Date();
        await this.saveProject(project);
        
        synced++;
      } catch (error) {
        console.error(`Failed to sync project ${project.id}:`, error);
        failed++;
      }
    }
    
    return { synced, failed };
  }

  // Utility Methods
  private async createThumbnail(blob: Blob, maxSize: number = 200): Promise<Blob> {
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.onload = () => {
        const canvas = document.createElement('canvas');
        const ctx = canvas.getContext('2d');
        
        // Calculate new dimensions
        let width = img.width;
        let height = img.height;
        
        if (width > height) {
          if (width > maxSize) {
            height = Math.round((height * maxSize) / width);
            width = maxSize;
          }
        } else {
          if (height > maxSize) {
            width = Math.round((width * maxSize) / height);
            height = maxSize;
          }
        }
        
        canvas.width = width;
        canvas.height = height;
        
        ctx?.drawImage(img, 0, 0, width, height);
        
        canvas.toBlob(
          (thumbnail) => resolve(thumbnail!),
          'image/jpeg',
          0.7
        );
      };
      
      img.onerror = reject;
      img.src = URL.createObjectURL(blob);
    });
  }

  // Cleanup
  async cleanupOldData(daysToKeep: number = 30): Promise<void> {
    if (!this.db) await this.init();
    
    const cutoffDate = new Date();
    cutoffDate.setDate(cutoffDate.getDate() - daysToKeep);
    
    // Clean old analytics
    const analytics = await this.getAnalytics(
      new Date(0), // Beginning of time
      cutoffDate
    );
    
    const tx = this.db!.transaction('analytics', 'readwrite');
    for (const item of analytics) {
      await tx.store.delete(item.id);
    }
    await tx.done;
  }
}
