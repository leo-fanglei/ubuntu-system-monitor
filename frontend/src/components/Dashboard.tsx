import React, { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, Progress, Table, Button, message, Tag, Space } from 'antd';
import { PlayCircleOutlined, PauseCircleOutlined, ReloadOutlined } from '@ant-design/icons';
import ReactECharts from 'echarts-for-react';
import { systemApi } from '../services/api';
import { SystemSnapshot, SystemInfo, MonitoringStatus } from '../types';

const Dashboard: React.FC = () => {
  const [snapshot, setSnapshot] = useState<SystemSnapshot | null>(null);
  const [systemInfo, setSystemInfo] = useState<SystemInfo | null>(null);
  const [monitoringStatus, setMonitoringStatus] = useState<MonitoringStatus | null>(null);
  const [loading, setLoading] = useState(false);
  const [autoRefresh, setAutoRefresh] = useState<NodeJS.Timeout | null>(null);

  // 加载数据
  const loadData = async () => {
    setLoading(true);
    try {
      const [snapshotData, infoData, statusData] = await Promise.all([
        systemApi.getSystemSnapshot().catch(() => null),
        systemApi.getSystemInfo().catch(() => null),
        systemApi.getMonitoringStatus().catch(() => null),
      ]);
      
      setSnapshot(snapshotData);
      setSystemInfo(infoData);
      setMonitoringStatus(statusData);
    } catch (error) {
      console.error('加载数据失败:', error);
      message.error('加载数据失败，请检查后端服务是否启动');
    } finally {
      setLoading(false);
    }
  };

  // 启动监控
  const startMonitoring = async () => {
    try {
      await systemApi.startMonitoring(5);
      message.success('监控已启动');
      await loadData();
      
      // 启动自动刷新
      if (autoRefresh) {
        clearInterval(autoRefresh);
      }
      const interval = setInterval(loadData, 5000);
      setAutoRefresh(interval);
    } catch (error) {
      message.error('启动监控失败');
    }
  };

  // 停止监控
  const stopMonitoring = async () => {
    try {
      await systemApi.stopMonitoring();
      message.success('监控已停止');
      await loadData();
      
      // 停止自动刷新
      if (autoRefresh) {
        clearInterval(autoRefresh);
        setAutoRefresh(null);
      }
    } catch (error) {
      message.error('停止监控失败');
    }
  };

  // 组件加载时获取数据
  useEffect(() => {
    loadData();
    
    return () => {
      if (autoRefresh) {
        clearInterval(autoRefresh);
      }
    };
  }, []);

  // 格式化字节数
  const formatBytes = (bytes: number): string => {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  // 格式化运行时间
  const formatUptime = (seconds: number): string => {
    const days = Math.floor(seconds / 86400);
    const hours = Math.floor((seconds % 86400) / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    return `${days}天 ${hours}小时 ${minutes}分钟`;
  };

  // CPU使用率图表配置
  const getCpuChartOptions = () => ({
    title: { text: 'CPU使用率', left: 'center' },
    tooltip: { formatter: '{a} <br/>{b} : {c}%' },
    series: [{
      name: 'CPU',
      type: 'gauge',
      detail: { formatter: '{value}%' },
      data: [{ value: snapshot?.cpu.usage_percent || 0, name: 'CPU使用率' }]
    }]
  });

  // 内存使用率图表配置
  const getMemoryChartOptions = () => ({
    title: { text: '内存使用率', left: 'center' },
    tooltip: { formatter: '{a} <br/>{b} : {c}%' },
    series: [{
      name: '内存',
      type: 'gauge',
      detail: { formatter: '{value}%' },
      data: [{ value: snapshot?.memory.usage_percent || 0, name: '内存使用率' }]
    }]
  });

  // 进程表格列配置
  const processColumns = [
    { title: 'PID', dataIndex: 'pid', key: 'pid', width: 80 },
    { title: '进程名', dataIndex: 'name', key: 'name', ellipsis: true },
    { title: '用户', dataIndex: 'username', key: 'username', width: 100 },
    { 
      title: 'CPU%', 
      dataIndex: 'cpu_percent', 
      key: 'cpu_percent', 
      width: 80,
      render: (value: number) => `${value.toFixed(1)}%`
    },
    { 
      title: '内存%', 
      dataIndex: 'memory_percent', 
      key: 'memory_percent', 
      width: 80,
      render: (value: number) => `${value.toFixed(1)}%`
    },
    { 
      title: '内存', 
      dataIndex: 'memory_info', 
      key: 'memory_info', 
      width: 100,
      render: (value: number) => formatBytes(value)
    },
    { 
      title: '状态', 
      dataIndex: 'status', 
      key: 'status', 
      width: 80,
      render: (status: string) => (
        <Tag color={status === 'running' ? 'green' : 'orange'}>{status}</Tag>
      )
    }
  ];

  return (
    <div style={{ padding: '24px' }}>
      <Row gutter={[16, 16]}>
        {/* 标题和控制按钮 */}
        <Col span={24}>
          <Card>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <h1 style={{ margin: 0 }}>🖥️ Ubuntu 系统监控</h1>
                <p style={{ margin: '8px 0 0 0', color: '#666' }}>
                  {systemInfo ? `${systemInfo.hostname} - ${systemInfo.platform} ${systemInfo.platform_release}` : '加载中...'}
                </p>
              </div>
              <Space>
                <Tag color={monitoringStatus?.active ? 'green' : 'red'}>
                  {monitoringStatus?.status || '未知'}
                </Tag>
                <Button 
                  icon={<ReloadOutlined />} 
                  onClick={loadData} 
                  loading={loading}
                >
                  刷新
                </Button>
                {monitoringStatus?.active ? (
                  <Button 
                    type="primary" 
                    danger
                    icon={<PauseCircleOutlined />} 
                    onClick={stopMonitoring}
                  >
                    停止监控
                  </Button>
                ) : (
                  <Button 
                    type="primary" 
                    icon={<PlayCircleOutlined />} 
                    onClick={startMonitoring}
                  >
                    启动监控
                  </Button>
                )}
              </Space>
            </div>
          </Card>
        </Col>

        {/* 系统概况 */}
        <Col span={24}>
          <Card title="系统概况" loading={loading}>
            <Row gutter={16}>
              <Col span={6}>
                <Statistic 
                  title="CPU使用率" 
                  value={snapshot?.cpu.usage_percent || 0} 
                  suffix="%" 
                  precision={1}
                />
              </Col>
              <Col span={6}>
                <Statistic 
                  title="内存使用率" 
                  value={snapshot?.memory.usage_percent || 0} 
                  suffix="%" 
                  precision={1}
                />
              </Col>
              <Col span={6}>
                <Statistic 
                  title="运行时间" 
                  value={snapshot ? formatUptime(snapshot.uptime) : '0天 0小时 0分钟'}
                />
              </Col>
              <Col span={6}>
                <Statistic 
                  title="CPU核心数" 
                  value={snapshot?.cpu.cores || 0} 
                />
              </Col>
            </Row>
          </Card>
        </Col>

        {/* CPU和内存图表 */}
        <Col span={12}>
          <Card loading={loading}>
            <ReactECharts option={getCpuChartOptions()} />
          </Card>
        </Col>
        <Col span={12}>
          <Card loading={loading}>
            <ReactECharts option={getMemoryChartOptions()} />
          </Card>
        </Col>

        {/* 磁盘使用情况 */}
        <Col span={12}>
          <Card title="磁盘使用情况" loading={loading}>
            {snapshot?.disks.map((disk, index) => (
              <div key={index} style={{ marginBottom: '16px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span>{disk.device} ({disk.mountpoint})</span>
                  <span>{formatBytes(disk.used)} / {formatBytes(disk.total)}</span>
                </div>
                <Progress 
                  percent={disk.usage_percent} 
                  status={disk.usage_percent > 80 ? 'exception' : 'normal'}
                />
              </div>
            ))}
          </Card>
        </Col>

        {/* 网络接口 */}
        <Col span={12}>
          <Card title="网络接口" loading={loading}>
            {snapshot?.network_interfaces.map((nic, index) => (
              <div key={index} style={{ marginBottom: '12px' }}>
                <h4>{nic.interface}</h4>
                <div>发送: {formatBytes(nic.bytes_sent)}</div>
                <div>接收: {formatBytes(nic.bytes_recv)}</div>
                <div>错误: 入({nic.errors_in}) 出({nic.errors_out})</div>
              </div>
            ))}
          </Card>
        </Col>

        {/* 进程列表 */}
        <Col span={24}>
          <Card title="CPU使用率最高的进程" loading={loading}>
            <Table
              columns={processColumns}
              dataSource={snapshot?.top_processes || []}
              rowKey="pid"
              size="small"
              pagination={false}
              scroll={{ x: true }}
            />
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default Dashboard;