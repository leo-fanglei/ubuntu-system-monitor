export interface CPUInfo {
  usage_percent: number;
  cores: number;
  frequency: number;
  temperature?: number;
}

export interface MemoryInfo {
  total: number;
  available: number;
  used: number;
  usage_percent: number;
  swap_total: number;
  swap_used: number;
  swap_percent: number;
}

export interface DiskInfo {
  device: string;
  mountpoint: string;
  fstype: string;
  total: number;
  used: number;
  free: number;
  usage_percent: number;
}

export interface NetworkInterface {
  interface: string;
  bytes_sent: number;
  bytes_recv: number;
  packets_sent: number;
  packets_recv: number;
  errors_in: number;
  errors_out: number;
  speed?: number;
}

export interface ProcessInfo {
  pid: number;
  name: string;
  username: string;
  cpu_percent: number;
  memory_percent: number;
  memory_info: number;
  status: string;
  create_time: number;
}

export interface SystemSnapshot {
  timestamp: string;
  cpu: CPUInfo;
  memory: MemoryInfo;
  disks: DiskInfo[];
  network_interfaces: NetworkInterface[];
  top_processes: ProcessInfo[];
  uptime: number;
  boot_time: number;
}

export interface SystemInfo {
  hostname: string;
  platform: string;
  platform_release: string;
  platform_version: string;
  architecture: string;
  processor: string;
  ram: string;
  mac_address: string;
  ip_address: string;
}

export interface MonitoringStatus {
  active: boolean;
  status: string;
}