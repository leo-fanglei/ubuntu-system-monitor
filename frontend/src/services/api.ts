import axios from 'axios';
import { SystemSnapshot, SystemInfo, MonitoringStatus } from '../types';

const API_BASE_URL = process.env.NODE_ENV === 'production' 
  ? '/api/v1' 
  : 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

export const systemApi = {
  // 获取系统信息
  getSystemInfo: async (): Promise<SystemInfo> => {
    const response = await api.get<SystemInfo>('/system/info');
    return response.data;
  },

  // 获取系统快照
  getSystemSnapshot: async (): Promise<SystemSnapshot> => {
    const response = await api.get<SystemSnapshot>('/system/snapshot');
    return response.data;
  },

  // 启动监控
  startMonitoring: async (interval: number = 5): Promise<{ message: string }> => {
    const response = await api.post(`/system/monitoring/start?interval=${interval}`);
    return response.data;
  },

  // 停止监控
  stopMonitoring: async (): Promise<{ message: string }> => {
    const response = await api.post('/system/monitoring/stop');
    return response.data;
  },

  // 获取监控状态
  getMonitoringStatus: async (): Promise<MonitoringStatus> => {
    const response = await api.get<MonitoringStatus>('/system/monitoring/status');
    return response.data;
  },
};

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    console.log('API请求:', config.method?.toUpperCase(), config.url);
    return config;
  },
  (error) => {
    console.error('API请求错误:', error);
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API响应错误:', error.response?.data || error.message);
    
    if (error.response?.status === 500) {
      console.error('服务器内部错误');
    } else if (error.response?.status === 404) {
      console.error('API端点未找到');
    } else if (error.code === 'ECONNREFUSED') {
      console.error('无法连接到服务器，请确保后端服务已启动');
    }
    
    return Promise.reject(error);
  }
);

export default api;