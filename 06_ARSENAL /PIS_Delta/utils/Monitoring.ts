// 📁 utils/Monitoring.ts
export class SystemMonitor {
  private static performanceEntries: PerformanceEntry[] = [];
  private static errors: Error[] = [];
  private static metrics: Record<string, any> = {};
  private static reportInterval = 60000; // 1 minute

  static startMonitoring(): void {
    // Monitor performance
    if ('PerformanceObserver' in window) {
      const observer = new PerformanceObserver((list) => {
        list.getEntries().forEach(entry => {
          this.performanceEntries.push(entry);
        });
      });
      
      observer.observe({ entryTypes: ['measure', 'resource', 'paint'] });
    }

    // Monitor errors
    window.addEventListener('error', (event) => {
      this.errors.push({
        message: event.message,
        filename: event.filename,
        lineno: event.lineno,
        colno: event.colno,
        error: event.error
      });
    });

    // Monitor memory (if supported)
    if ('memory' in performance) {
      setInterval(() => {
        // @ts-ignore
        this.metrics.memory = performance.memory;
      }, 10000);
    }

    // Report periodically
    setInterval(() => this.reportToServer(), this.reportInterval);
  }

  static logMetric(name: string, value: any): void {
    this.metrics[name] = value;
  }

  static logTiming(startMark: string, endMark: string, name: string): void {
    performance.mark(endMark);
    performance.measure(name, startMark, endMark);
  }

  static async reportToServer(): Promise<void> {
    const report = {
      timestamp: new Date().toISOString(),
      userAgent: navigator.userAgent,
      screenResolution: `${window.screen.width}x${window.screen.height}`,
      connectionType: (navigator as any).connection?.effectiveType || 'unknown',
      performance: this.performanceEntries.slice(-100), // Last 100 entries
      errors: this.errors.slice(-50), // Last 50 errors
      metrics: this.metrics,
      memory: this.metrics.memory,
      sessionDuration: performance.now()
    };

    try {
      // Send to analytics server
      await fetch('https://analytics.deltagrading.com/report', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(report)
      });

      // Clear old data
      this.performanceEntries = [];
      this.errors = [];
    } catch (error) {
      console.warn('Failed to send analytics:', error);
    }
  }

  static getDiagnostics(): {
    loadTime: number;
    memoryUsage: number;
    errorCount: number;
    avgProcessingTime: number;
  } {
    const loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
    const memoryUsage = this.metrics.memory?.usedJSHeapSize || 0;
    const errorCount = this.errors.length;
    
    const processingTimes = this.performanceEntries
      .filter(e => e.name.includes('process'))
      .map(e => e.duration);
    
    const avgProcessingTime = processingTimes.length > 0
      ? processingTimes.reduce((a, b) => a + b, 0) / processingTimes.length
      : 0;

    return {
      loadTime,
      memoryUsage,
      errorCount,
      avgProcessingTime
    };
  }
}
