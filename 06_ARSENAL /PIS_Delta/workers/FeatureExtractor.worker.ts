// 📁 workers/FeatureExtractor.worker.ts
importScripts('https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.10.0/dist/tf.min.js');

self.onmessage = async (e) => {
  const { id, imageData, task } = e.data;
  
  try {
    switch (task) {
      case 'extract-metrics':
        const metrics = await extractPaperMetrics(imageData);
        self.postMessage({ id, type: 'metrics', data: metrics });
        break;
        
      case 'calculate-delta':
        const delta = await calculateDeltaMatrix(imageData.papers);
        self.postMessage({ id, type: 'delta-matrix', data: delta });
        break;
        
      case 'cluster-papers':
        const clusters = await performClustering(imageData.papers, imageData.threshold);
        self.postMessage({ id, type: 'clusters', data: clusters });
        break;
        
      case 'optimize-weights':
        const optimizedWeights = await optimizeWeights(imageData.trainingData);
        self.postMessage({ id, type: 'optimized-weights', data: optimizedWeights });
        break;
    }
  } catch (error) {
    self.postMessage({ id, type: 'error', error: error.message });
  }
};

async function extractPaperMetrics(imageBlob: Blob): Promise<PaperMetrics> {
  // Load image with TensorFlow.js
  const img = new Image();
  const bitmap = await createImageBitmap(imageBlob);
  
  const canvas = new OffscreenCanvas(bitmap.width, bitmap.height);
  const ctx = canvas.getContext('2d');
  ctx?.drawImage(bitmap, 0, 0);
  
  // Convert to tensor
  const tensor = tf.browser.fromPixels(canvas);
  
  // Extract features using computer vision algorithms
  const metrics = {
    slantAngle: await calculateSlantAngle(tensor),
    textDensity: await calculateTextDensity(tensor),
    avgCharHeight: await estimateCharHeight(tensor),
    // ... other metrics
  };
  
  tensor.dispose();
  return metrics;
}

async function calculateDeltaMatrix(papers: Array<{id: string, metrics: any}>): Promise<number[][]> {
  const n = papers.length;
  const matrix = new Array(n).fill(0).map(() => new Array(n).fill(0));
  
  for (let i = 0; i < n; i++) {
    for (let j = i; j < n; j++) {
      if (i === j) {
        matrix[i][j] = 0;
      } else {
        const delta = calculateDelta(papers[i].metrics, papers[j].metrics);
        matrix[i][j] = delta;
        matrix[j][i] = delta;
      }
    }
  }
  
  return matrix;
}

async function performClustering(papers: any[], threshold: number): Promise<any[]> {
  // DBSCAN clustering in Web Worker
  const clusters = [];
  const visited = new Set();
  
  for (let i = 0; i < papers.length; i++) {
    if (visited.has(i)) continue;
    
    visited.add(i);
    const neighbors = findNeighbors(i, papers, threshold);
    
    if (neighbors.length >= 2) {
      const cluster = expandCluster(i, neighbors, papers, threshold, visited);
      clusters.push(cluster);
    }
  }
  
  return clusters;
}
