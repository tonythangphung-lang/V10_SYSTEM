// 📁 components/TeacherDashboard.tsx
import React, { useState, useEffect } from 'react';
import { DeltaGradingAPI } from '../server/api-client';
import { IndexedDBManager } from '../utils/IndexedDBManager';

const TeacherDashboard: React.FC = () => {
  const [teachers, setTeachers] = useState<any[]>([]);
  const [currentTeacher, setCurrentTeacher] = useState<any>(null);
  const [collaborators, setCollaborators] = useState<any[]>([]);
  const [sharedProjects, setSharedProjects] = useState<any[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const api = DeltaGradingAPI.getInstance();
  const db = IndexedDBManager.getInstance();

  // Load teacher data
  useEffect(() => {
    loadTeacherData();
  }, []);

  const loadTeacherData = async () => {
    const userData = localStorage.getItem('delta_user');
    if (userData) {
      setCurrentTeacher(JSON.parse(userData));
      
      // Load collaborators
      const collaborators = await api.getCollaborators();
      setCollaborators(collaborators);
      
      // Load shared projects
      const shared = await api.getSharedProjects();
      setSharedProjects(shared);
    }
  };

  const inviteCollaborator = async (email: string, role: 'viewer' | 'editor') => {
    setIsLoading(true);
    try {
      await api.inviteCollaborator(currentTeacher.id, email, role);
      alert('Đã gửi lời mời!');
    } catch (error) {
      alert('Gửi lời mời thất bại');
    } finally {
      setIsLoading(false);
    }
  };

  const shareProject = async (projectId: string, teacherIds: string[]) => {
    setIsLoading(true);
    try {
      await api.shareProject(projectId, teacherIds);
      alert('Đã chia sẻ project!');
    } catch (error) {
      alert('Chia sẻ thất bại');
    } finally {
      setIsLoading(false);
    }
  };

  const createTeam = async (teamName: string, members: string[]) => {
    setIsLoading(true);
    try {
      const team = await api.createTeam(teamName, members);
      alert(`Đã tạo nhóm ${team.name}`);
    } catch (error) {
      alert('Tạo nhóm thất bại');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 to-gray-950 text-white p-6">
      <div className="max-w-7xl mx-auto">
        
        {/* Teacher Profile */}
        <div className="bg-gradient-to-r from-blue-900/30 to-purple-900/30 rounded-xl p-6 mb-6 border border-blue-700/50">
          <div className="flex items-center space-x-4">
            <div className="w-16 h-16 rounded-full bg-gradient-to-r from-blue-500 to-purple-500 flex items-center justify-center text-2xl">
              {currentTeacher?.name?.charAt(0) || 'T'}
            </div>
            <div>
              <h1 className="text-2xl font-bold">{currentTeacher?.name}</h1>
              <p className="text-gray-400">{currentTeacher?.email}</p>
              <p className="text-sm text-blue-400">{currentTeacher?.school}</p>
            </div>
          </div>
        </div>

        {/* Collaboration Section */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Collaborators List */}
          <div className="lg:col-span-2 bg-gray-800/50 rounded-xl p-6 border border-gray-700">
            <h2 className="text-xl font-semibold mb-4">👥 Cộng tác viên</h2>
            
            <div className="space-y-4">
              {collaborators.map((collab) => (
                <div key={collab.id} className="flex items-center justify-between p-4 bg-gray-900/30 rounded-lg">
                  <div className="flex items-center space-x-3">
                    <div className="w-10 h-10 rounded-full bg-gradient-to-r from-green-500 to-emerald-500 flex items-center justify-center">
                      {collab.name.charAt(0)}
                    </div>
                    <div>
                      <div className="font-medium">{collab.name}</div>
                      <div className="text-sm text-gray-400">{collab.role}</div>
                    </div>
                  </div>
                  <div className="text-sm px-3 py-1 rounded bg-blue-900/30">
                    {collab.sharedProjects} projects
                  </div>
                </div>
              ))}
            </div>

            {/* Invite Form */}
            <div className="mt-6 p-4 bg-gray-900/30 rounded-lg">
              <h3 className="font-medium mb-3">📨 Mời cộng tác viên</h3>
              <div className="flex space-x-2">
                <input
                  type="email"
                  placeholder="Email đồng nghiệp"
                  className="flex-1 px-4 py-2 bg-gray-800 border border-gray-700 rounded-lg"
                />
                <select className="px-4 py-2 bg-gray-800 border border-gray-700 rounded-lg">
                  <option value="viewer">Xem</option>
                  <option value="editor">Sửa</option>
                </select>
                <button
                  onClick={() => inviteCollaborator('email@example.com', 'editor')}
                  className="px-4 py-2 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg font-medium"
                  disabled={isLoading}
                >
                  {isLoading ? 'Đang gửi...' : 'Mời'}
                </button>
              </div>
            </div>
          </div>

          {/* Shared Projects */}
          <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700">
            <h2 className="text-xl font-semibold mb-4">📂 Projects được chia sẻ</h2>
            
            <div className="space-y-4">
              {sharedProjects.map((project) => (
                <div key={project.id} className="p-4 bg-gray-900/30 rounded-lg hover:bg-gray-900/50 cursor-pointer">
                  <div className="flex justify-between items-start mb-2">
                    <div className="font-medium">{project.name}</div>
                    <div className="text-xs px-2 py-1 bg-green-900/30 rounded">
                      {project.permission}
                    </div>
                  </div>
                  <div className="text-sm text-gray-400">
                    Chia sẻ bởi: {project.ownerName}
                  </div>
                  <div className="text-xs text-gray-500 mt-2">
                    {project.paperCount} bài • {project.sharedDate}
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Team Management */}
        <div className="mt-6 bg-gradient-to-r from-green-900/20 to-emerald-900/20 rounded-xl p-6 border border-green-700/50">
          <h2 className="text-xl font-semibold mb-4">🏫 Quản lý nhóm giáo viên</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="p-4 bg-black/30 rounded-lg">
              <div className="text-3xl mb-2">👨‍🏫</div>
              <div className="font-bold">Giáo viên chủ nhiệm</div>
              <div className="text-sm text-gray-400 mt-2">Toàn quyền truy cập, phân công công việc</div>
            </div>
            
            <div className="p-4 bg-black/30 rounded-lg">
              <div className="text-3xl mb-2">👩‍🏫</div>
              <div className="font-bold">Giáo viên bộ môn</div>
              <div className="text-sm text-gray-400 mt-2">Chỉ xem và chấm bài môn được phân công</div>
            </div>
            
            <div className="p-4 bg-black/30 rounded-lg">
              <div className="text-3xl mb-2">🧑‍🎓</div>
              <div className="font-bold">Trợ giảng</div>
              <div className="text-sm text-gray-400 mt-2">Hỗ trợ upload và phân loại bài tập</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TeacherDashboard;
