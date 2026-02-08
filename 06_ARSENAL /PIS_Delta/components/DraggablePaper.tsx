// 📁 components/DraggablePaper.tsx
import React from 'react';
import { useDrag } from 'react-dnd';

interface DraggablePaperProps {
  paper: {
    id: string;
    url: string;
    fileName: string;
    thumbnail?: string;
  };
  clusterId: string;
  index: number;
}

const DraggablePaper: React.FC<DraggablePaperProps> = ({ paper, clusterId, index }) => {
  const [{ isDragging }, drag] = useDrag(() => ({
    type: 'paper',
    item: { 
      id: paper.id, 
      clusterId,
      originalIndex: index 
    },
    collect: (monitor) => ({
      isDragging: monitor.isDragging(),
    }),
    end: (item, monitor) => {
      const didDrop = monitor.didDrop();
      if (!didDrop) {
        // Item không được thả vào drop zone hợp lệ
        // Có thể thêm hiệu ứng trở về vị trí cũ
      }
    },
  }));

  return (
    <div
      ref={drag}
      className={`relative group cursor-move transition-all ${isDragging ? 'opacity-50 scale-95' : 'hover:scale-105'}`}
      style={{ cursor: isDragging ? 'grabbing' : 'grab' }}
    >
      <img
        src={paper.thumbnail || paper.url}
        alt={paper.fileName}
        className="w-20 h-28 object-cover rounded-lg border-2 border-gray-600 group-hover:border-blue-500 shadow-lg"
        loading="lazy"
      />
      <div className="absolute -top-2 -right-2 w-6 h-6 bg-blue-600 rounded-full text-xs flex items-center justify-center font-bold">
        {index + 1}
      </div>
      <div className="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent opacity-0 group-hover:opacity-100 rounded-lg flex items-end p-2 transition-opacity">
        <span className="text-xs text-white truncate">{paper.fileName}</span>
      </div>
      {isDragging && (
        <div className="absolute inset-0 border-2 border-dashed border-blue-500 rounded-lg animate-pulse"></div>
      )}
    </div>
  );
};

export default DraggablePaper;
