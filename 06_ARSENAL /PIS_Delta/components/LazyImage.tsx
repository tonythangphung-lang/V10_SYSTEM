// 📁 components/LazyImage.tsx
import React, { useState, useEffect, useRef } from 'react';
import { useInView } from 'react-intersection-observer';

interface LazyImageProps {
  src: string;
  alt: string;
  thumbnail?: string;
  width?: number;
  height?: number;
  className?: string;
  onLoad?: () => void;
  onError?: () => void;
}

const LazyImage: React.FC<LazyImageProps> = ({
  src,
  alt,
  thumbnail,
  width,
  height,
  className = '',
  onLoad,
  onError
}) => {
  const [isLoaded, setIsLoaded] = useState(false);
  const [imageSrc, setImageSrc] = useState(thumbnail || '');
  const [isError, setIsError] = useState(false);
  
  const { ref, inView } = useInView({
    triggerOnce: true,
    rootMargin: '200px', // Start loading when 200px from viewport
    threshold: 0.1
  });

  const imgRef = useRef<HTMLImageElement>(null);

  useEffect(() => {
    if (inView && !isLoaded && !isError) {
      const img = new Image();
      img.src = src;
      
      img.onload = () => {
        setImageSrc(src);
        setIsLoaded(true);
        onLoad?.();
      };
      
      img.onerror = () => {
        setIsError(true);
        onError?.();
      };
    }
  }, [inView, src, isLoaded, isError, onLoad, onError]);

  return (
    <div
      ref={ref}
      className={`relative overflow-hidden ${className}`}
      style={{ width, height }}
    >
      {/* Thumbnail placeholder */}
      {thumbnail && !isLoaded && !isError && (
        <img
          src={thumbnail}
          alt={`${alt} (thumbnail)`}
          className="absolute inset-0 w-full h-full object-cover blur-sm scale-105"
          loading="lazy"
        />
      )}
      
      {/* Loading skeleton */}
      {!isLoaded && !isError && !thumbnail && (
        <div className="absolute inset-0 bg-gradient-to-r from-gray-800 to-gray-700 animate-pulse" />
      )}
      
      {/* Main image */}
      <img
        ref={imgRef}
        src={imageSrc}
        alt={alt}
        className={`w-full h-full object-cover transition-opacity duration-300 ${
          isLoaded ? 'opacity-100' : 'opacity-0'
        }`}
        loading="lazy"
        decoding="async"
        sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
      />
      
      {/* Error state */}
      {isError && (
        <div className="absolute inset-0 flex items-center justify-center bg-red-900/20">
          <div className="text-center p-4">
            <div className="text-2xl mb-2">⚠️</div>
            <div className="text-sm">Không thể tải ảnh</div>
          </div>
        </div>
      )}
    </div>
  );
};

// Higher Order Component for batch lazy loading
export const withLazyLoading = <P extends object>(
  Component: React.ComponentType<P>
): React.FC<P> => {
  return (props: P) => {
    const { ref, inView } = useInView({
      triggerOnce: true,
      rootMargin: '100px',
      threshold: 0.1
    });

    return (
      <div ref={ref}>
        {inView ? <Component {...props} /> : (
          <div className="min-h-[200px] bg-gradient-to-r from-gray-800 to-gray-700 rounded animate-pulse" />
        )}
      </div>
    );
  };
};

// Image preloader utility
export class ImagePreloader {
  private static cache = new Map<string, boolean>();
  private static queue: string[] = [];
  private static maxConcurrent = 3;
  private static loading = 0;

  static async preloadImages(urls: string[]): Promise<void> {
    return new Promise((resolve) => {
      urls.forEach(url => {
        if (!this.cache.has(url)) {
          this.queue.push(url);
        }
      });

      const processNext = () => {
        if (this.queue.length === 0 && this.loading === 0) {
          resolve();
          return;
        }

        while (this.loading < this.maxConcurrent && this.queue.length > 0) {
          const url = this.queue.shift()!;
          this.loadImage(url).finally(processNext);
          this.loading++;
        }
      };

      processNext();
    });
  }

  private static async loadImage(url: string): Promise<void> {
    return new Promise((resolve) => {
      const img = new Image();
      img.onload = () => {
        this.cache.set(url, true);
        this.loading--;
        resolve();
      };
      img.onerror = () => {
        this.cache.set(url, false);
        this.loading--;
        resolve();
      };
      img.src = url;
    });
  }

  static isLoaded(url: string): boolean {
    return this.cache.get(url) || false;
  }

  static clearCache(): void {
    this.cache.clear();
    this.queue = [];
    this.loading = 0;
  }
}
