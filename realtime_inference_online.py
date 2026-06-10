import os
import torch
import numpy as np
import serial
import serial.tools.list_ports
import time
import threading
import signal
from queue import Queue
import argparse
import struct

from model import ResNet10
from utils.layer_op import transfer_model

class DataLoaderOnline():
    def __init__(self):
        super(DataLoaderOnline, self).__init__()
        
        ports_list = list(serial.tools.list_ports.comports())
        if len(ports_list) <= 0:
            print("[!] 当前电脑未检测到串口")
        else:
            print("[*] 自动检测到以下串口: ")
            for comport in ports_list:
                print(f"    - {list(comport)[0]} : {list(comport)[1]}")
        
        signal.signal(signal.SIGINT, self.close)
        time.sleep(1)
        self.queue = Queue(maxsize=5)
        self.t1 = threading.Thread(target=self.read_thread)
        self.flag_running = False

    def open(self, port_name='COM8'):
        try:
            self.m_serial = serial.Serial(port_name, 115200, timeout=1)
            if self.m_serial.isOpen():
                print(f"[*] ✅ 成功连接单片机串口: {port_name}")
                # 💥 核心修复：还原为单片机唯一能听懂的触发指令
                self.send_data('Run Ascii\r\n')
                return True
            return False
        except Exception as e:
            print(f"[错误] 串口打开失败: {e}")
            return False

    def close(self, signal=None, frame=None):
        self.flag_running = False
        if hasattr(self, 't1') and self.t1.is_alive():
            self.t1.join()

        if hasattr(self, 'm_serial') and self.m_serial.isOpen():
            self.m_serial.write('Stop\r\n'.encode('utf-8'))
            self.m_serial.close()
        print('\n[*] 🛑 已安全关闭串口并退出程序.')
        exit()

    def send_data(self, send_value):
        if not self.m_serial.isOpen():
            return
        self.m_serial.write(send_value.encode('utf-8'))

    def start_read(self):
        self.flag_running = True
        self.geo_cnt = 0
        self.geo_data = np.zeros(75, dtype=np.double)
        self.t1.start()
        print("[*] 🧵 后台二进制解析线程已启动，锁定 DEADBEEF 帧头中...")

    def read_thread(self):
        buffer = b''
        sync_word = b'\xde\xad\xbe\xef' 
        frame_size = 300 # 75 个 float * 4 字节 = 300 字节

        while self.flag_running:
            try:
                if self.m_serial.in_waiting > 0:
                    buffer += self.m_serial.read(self.m_serial.in_waiting)
                else:
                    time.sleep(0.001)
                    continue

                # 在缓冲区中寻找完整的帧
                while True:
                    idx = buffer.find(sync_word)
                    if idx == -1:
                        buffer = buffer[-3:] if len(buffer) >= 3 else buffer
                        break

                    # 找到了 DEADBEEF，检查后面的数据够不够 300 字节
                    if len(buffer) >= idx + 4 + frame_size:
                        frame_bytes = buffer[idx + 4 : idx + 4 + frame_size]
                        buffer = buffer[idx + 4 + frame_size :]

                        try:
                            # 暴力小端解包为 75 个 float
                            floats = struct.unpack('<75f', frame_bytes)
                            if self.queue.full():
                                self.queue.get() 
                            self.queue.put(floats)
                        except struct.error:
                            pass
                    else:
                        break # 等待串口接收更多数据拼接

            except Exception:
                pass

    def get_tensor_data(self):
        if self.queue.empty():
            return None, False

        floats_tuple = self.queue.get()
        data = np.array(floats_tuple, dtype=np.double)

        if len(data) != 75:
            return None, False

        # --- 动态地磁校准 (前 50 帧) ---
        if self.geo_cnt < 50:    
            self.geo_data = self.geo_data + data
            self.geo_cnt = self.geo_cnt + 1
            if self.geo_cnt == 50:
                self.geo_data = self.geo_data / 50.0
                print("\n[*] ✅ 动态环境底噪校准完成！开始输出预测结果...")
            
            return torch.zeros((1, 3, 5, 5)), False
            
        # --- 正常推理预处理 ---
        else:
            data_clean = data - self.geo_data
            data_shaped = data_clean.reshape(-1, 5, 5, 3).transpose(0, 3, 1, 2) / 10000.0   #
            tensor_data = torch.from_numpy(data_shaped).float()
            return tensor_data, True

# =========================================================
# 模块 2：极简实时推理主干
# =========================================================
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=str, default='COM8', help='传感器串口号')
    parser.add_argument('--gpu_id', type=str, default='0')
    parser.add_argument('--model_path', type=str, default='./results/magnet_19mm/best_test_model.pt')
    cfg = parser.parse_args()

    device = torch.device(f"cuda:{cfg.gpu_id}" if torch.cuda.is_available() else "cpu")
    print(f"[*] 当前计算设备: {device}")

    # 1. 加载模型
    model = ResNet10().to(device)
    if not os.path.exists(cfg.model_path):
        print(f"[错误] 找不到模型权重文件: {cfg.model_path}")
        return
    model = transfer_model(cfg.model_path, model, device)
    model.eval()
    print(f"[*] ✅ PoseNet 模型加载成功")

    cali_flag = torch.tensor([False], dtype=torch.bool).to(device)

    # 2. 启动数据流
    data_loader = DataLoaderOnline()
    if not data_loader.open(cfg.port):
        return
    data_loader.start_read()

    print("[*] ⏳ 警告：请立刻将磁环拿开！正在采集前 50 帧背景环境地磁...")

    # 3. 实时推理主循环
    try:
        while True:
            tensor_data, is_ready = data_loader.get_tensor_data()
            
            if tensor_data is None:
                continue
                
            if not is_ready:
                print(f"\r[系统校准中] 进度: {data_loader.geo_cnt}/50", end="")
                continue

            tensor_data = tensor_data.to(device)

            with torch.no_grad():
                pos_pred, ori_pred, _ = model((cali_flag, tensor_data))

            ori_pred[:, 0:2] = torch.nn.functional.normalize(ori_pred[:, 0:2], p=2, dim=1)
            ori_pred[:, 2:4] = torch.nn.functional.normalize(ori_pred[:, 2:4], p=2, dim=1)
            ori_pred[:, 4:6] = torch.nn.functional.normalize(ori_pred[:, 4:6], p=2, dim=1)
            
            alpha = np.degrees(np.arctan2(ori_pred[0, 0].item(), ori_pred[0, 1].item()))
            beta  = np.degrees(np.arctan2(ori_pred[0, 2].item(), ori_pred[0, 3].item()))
            gamma = np.degrees(np.arctan2(ori_pred[0, 4].item(), ori_pred[0, 5].item())) / 2.0
            
            pos = pos_pred[0].cpu().numpy()

            print(f"\r[实时 6-DoF] X:{pos[0]:7.2f} mm | Y:{pos[1]:7.2f} mm | Z:{pos[2]:7.2f} mm || "
                  f"α:{alpha:7.2f}° | β:{beta:7.2f}° | γ:{gamma:7.2f}°", end="")

    except KeyboardInterrupt:
        data_loader.close()

if __name__ == "__main__":
    main()