// 📁 components/DropZone.tsx
import React, { useState } from 'react';
import { useDrop } from 'react-dnd';

interface DropZoneProps {
  clusterId: string;
  onDrop: (paperId: string, fromClusterId: string) => void;
  children: React.ReactNode;
}

const DropZone: React.FC<DropZoneProps> = ({ clusterId, onDrop, children }) => {
  const [isOver, setIsOver] = useState(false);

  const [{ isOver: isDropping }, drop] = useDrop(() => ({
    accept: 'paper',
    drop: (item: { id: string; clusterId: string }) => {
      if (item.clusterId !== clusterId) {
        onDrop(item.id, item.clusterId);
      }
      return { clusterId };
    },
    hover: () => setIsOver(true),
    collect: (monitor) => ({
      isOver: monitor.isOver(),
      canDrop: monitor.canDrop(),
    }),
  }));

  return (
    <div
      ref={drop}
      className={`relative min-h-[200px] rounded-xl transition-all duration-200 ${
        isDropping
          ? 'bg-gradient-to-r from-blue-500/20 to-purple-500/20 border-2 border-dashed border-blue-500'
          : isOver
          ? 'bg-gradient-to-r from-blue-500/10 to-purple-500/10 border-2 border-blue-300/50'
          : 'bg-gray-800/30 border border-gray-700'
      }`}
      onMouseLeave={() => setIsOver(false)}
    >
      {children}
      {isDropping && (
        <div className="absolute inset-0 flex items-center justify-center bg-black/40 rounded-xl">
          <div className="text-center">
            <div className="text-4xl mb-2">🎯</div>
            <div className="font-bold text-white">Thả bài vào đây</div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DropZone;
