import psutil
import platform
import socket
import uuid
from datetime import datetime
from typing import List, Optional
from ..models.system_info import (
    CPUInfo, MemoryInfo, DiskInfo, NetworkInterface, 
    ProcessInfo, SystemSnapshot, SystemInfo
)


class SystemCollector:
    """系统信息收集器"""
    
    def __init__(self):
        self._last_network_stats = {}
    
    def get_cpu_info(self) -> CPUInfo:
        """获取CPU信息"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_count = psutil.cpu_count()
            cpu_freq = psutil.cpu_freq()
            frequency = cpu_freq.current if cpu_freq else 0.0
            
            # 尝试获取CPU温度（Linux系统）
            temperature = None
            try:
                sensors = psutil.sensors_temperatures()
                if sensors:
                    # 通常CPU温度在coretemp中
                    for name, entries in sensors.items():
                        if 'coretemp' in name.lower() or 'cpu' in name.lower():
                            if entries:
                                temperature = entries[0].current
                                break
            except (AttributeError, OSError):
                pass
            
            return CPUInfo(
                usage_percent=cpu_percent,
                cores=cpu_count,
                frequency=frequency,
                temperature=temperature
            )
        except Exception as e:
            print(f"获取CPU信息失败: {e}")
            return CPUInfo(usage_percent=0.0, cores=0, frequency=0.0)
    
    def get_memory_info(self) -> MemoryInfo:
        """获取内存信息"""
        try:
            memory = psutil.virtual_memory()
            swap = psutil.swap_memory()
            
            return MemoryInfo(
                total=memory.total,
                available=memory.available,
                used=memory.used,
                usage_percent=memory.percent,
                swap_total=swap.total,
                swap_used=swap.used,
                swap_percent=swap.percent
            )
        except Exception as e:
            print(f"获取内存信息失败: {e}")
            return MemoryInfo(
                total=0, available=0, used=0, usage_percent=0.0,
                swap_total=0, swap_used=0, swap_percent=0.0
            )
    
    def get_disk_info(self) -> List[DiskInfo]:
        """获取磁盘信息"""
        disks = []
        try:
            for partition in psutil.disk_partitions():
                try:
                    usage = psutil.disk_usage(partition.mountpoint)
                    disk_info = DiskInfo(
                        device=partition.device,
                        mountpoint=partition.mountpoint,
                        fstype=partition.fstype,
                        total=usage.total,
                        used=usage.used,
                        free=usage.free,
                        usage_percent=usage.used / usage.total * 100 if usage.total > 0 else 0
                    )
                    disks.append(disk_info)
                except (PermissionError, OSError):
                    continue
        except Exception as e:
            print(f"获取磁盘信息失败: {e}")
        
        return disks
    
    def get_network_info(self) -> List[NetworkInterface]:
        """获取网络接口信息"""
        interfaces = []
        try:
            net_io = psutil.net_io_counters(pernic=True)
            for interface, stats in net_io.items():
                if interface == 'lo':  # 跳过环回接口
                    continue
                
                network_info = NetworkInterface(
                    interface=interface,
                    bytes_sent=stats.bytes_sent,
                    bytes_recv=stats.bytes_recv,
                    packets_sent=stats.packets_sent,
                    packets_recv=stats.packets_recv,
                    errors_in=stats.errin,
                    errors_out=stats.errout
                )
                interfaces.append(network_info)
        except Exception as e:
            print(f"获取网络信息失败: {e}")
        
        return interfaces
    
    def get_top_processes(self, limit: int = 10) -> List[ProcessInfo]:
        """获取CPU使用率最高的进程"""
        processes = []
        try:
            # 获取所有进程并按CPU使用率排序
            all_processes = []
            for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent', 'memory_info', 'status', 'create_time']):
                try:
                    info = proc.info
                    if info['cpu_percent'] is None:
                        info['cpu_percent'] = 0.0
                    if info['memory_percent'] is None:
                        info['memory_percent'] = 0.0
                    if info['memory_info'] is None:
                        info['memory_info'] = 0
                    else:
                        info['memory_info'] = info['memory_info'].rss
                    
                    all_processes.append(info)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue
            
            # 按CPU使用率排序并取前N个
            all_processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
            
            for proc_info in all_processes[:limit]:
                process = ProcessInfo(
                    pid=proc_info['pid'],
                    name=proc_info['name'] or 'Unknown',
                    username=proc_info['username'] or 'Unknown',
                    cpu_percent=proc_info['cpu_percent'],
                    memory_percent=proc_info['memory_percent'],
                    memory_info=proc_info['memory_info'],
                    status=proc_info['status'],
                    create_time=proc_info['create_time'] or 0.0
                )
                processes.append(process)
                
        except Exception as e:
            print(f"获取进程信息失败: {e}")
        
        return processes
    
    def get_system_snapshot(self) -> SystemSnapshot:
        """获取系统快照"""
        try:
            boot_time = psutil.boot_time()
            current_time = datetime.now().timestamp()
            uptime = current_time - boot_time
            
            return SystemSnapshot(
                timestamp=datetime.now(),
                cpu=self.get_cpu_info(),
                memory=self.get_memory_info(),
                disks=self.get_disk_info(),
                network_interfaces=self.get_network_info(),
                top_processes=self.get_top_processes(),
                uptime=uptime,
                boot_time=boot_time
            )
        except Exception as e:
            print(f"获取系统快照失败: {e}")
            raise
    
    def get_system_info(self) -> SystemInfo:
        """获取系统基础信息"""
        try:
            hostname = socket.gethostname()
            
            # 获取IP地址
            try:
                # 连接到外部地址以获取本地IP
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                ip_address = s.getsockname()[0]
                s.close()
            except Exception:
                ip_address = "127.0.0.1"
            
            # 获取MAC地址
            mac_address = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff) 
                                   for elements in range(0, 2*6, 2)][::-1])
            
            # 获取内存大小
            memory = psutil.virtual_memory()
            ram_gb = round(memory.total / (1024**3), 2)
            
            return SystemInfo(
                hostname=hostname,
                platform=platform.system(),
                platform_release=platform.release(),
                platform_version=platform.version(),
                architecture=platform.machine(),
                processor=platform.processor(),
                ram=f"{ram_gb} GB",
                mac_address=mac_address,
                ip_address=ip_address
            )
        except Exception as e:
            print(f"获取系统信息失败: {e}")
            raise