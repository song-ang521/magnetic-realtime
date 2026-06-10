# Magnetic Realtime Online —— 实时在线 6-DoF 推理系统

> **定位**: 磁场定位系统的**生产部署版本**，直接连接硬件传感器进行实时位姿估计。  
> **关联项目**: 模型来自 `annular_magnet`，代码为精简部署版。

---

## 📁 目录结构

```
Magnetic_Realtime_online/
├── realtime_inference_online.py   # ★ 核心：串口实时推理（二进制DEADBEEF协议）
├── model.py                       #    模型定义 ResNet10（与 annular_magnet 相同）
├── dump.py                        #    数据导出工具
├── make_ppt.py                    #    PPT自动生成脚本（用于汇报展示）
├── test_serial.py                 #    串口通信测试
├── planar_default.json            #    传感器阵列配置
├── utils/
│   ├── layer_op.py                #    模型权重迁移工具
│   └── metric.py                  #    姿态误差评估
└── results/magnet_19mm/
    └── best_test_model.pt         #    预训练模型权重 (~33.5MB)
```

---

## 🚀 快速使用

```bash
# 连接传感器，启动实时推理
python realtime_inference_online.py --port COM8 --gpu_id 0

# 测试串口通信是否正常
python test_serial.py

# 生成汇报PPT
python make_ppt.py
```

---

## 🔧 核心：realtime_inference_online.py

### 数据流

```
串口(115200bps) → DEADBEEF帧头检测 → 300字节帧 → struct解包(75 float)
  → 前50帧计算地磁偏置(动态校准)
  → 减去偏置 → reshape(3,5,5) → /10000.0(量纲归一化)
  → ResNet10推理 → L2归一化方向向量 → arctan2解码欧拉角
  → 终端实时打印 (X,Y,Z) + (α,β,γ)
```

### 关键参数

| 参数 | 值 | 说明 |
|------|-----|------|
| 串口波特率 | 115200 | 高速采集 |
| 帧头 | DEADBEEF | 二进制同步字 |
| 帧长 | 300字节 | 75×4字节(float) |
| 校准帧数 | 50帧 | 动态地磁偏置估计 |
| 量纲归一化 | /10000.0 | 输入缩放 |
| 模型 | ResNet10 | 与环形磁铁训练一致 |

---

## 📊 与 annular_magnet 的关系

| 对比维度 | annular_magnet | Magnetic_Realtime_online |
|---------|----------------|-------------------------|
| 定位 | 研究+训练平台 | 生产部署版本 |
| 代码量 | 17个.py文件 | 7个.py文件 |
| 训练能力 | ✅ 完整训练管线 | ❌ 仅推理 |
| 串口协议 | ASCII | 二进制(DEADBEEF) |
| 数据格式 | 同时支持理论+真实 | 仅真实硬件 |
| 模型 | ResNet10 | 同一模型 |
| 量纲归一化 | /1000.0 | /10000.0 |

> ⚠️ 注意量纲差异：训练用 `/1000`，实时推理用 `/10000`。这是因为真实硬件的传感器量程与理论数据不同。

---

## 🛠️ 辅助脚本

### make_ppt.py
- 基于 `python-pptx` 库自动生成汇报演示文稿
- 配色：深蓝黑背景 + 青蓝/紫色高亮
- 格式：13.33×7.5英寸宽屏

### dump.py
- 数据导出工具，用于保存串口采集的原始数据

### test_serial.py
- 验证串口连接和数据读取是否正常

---

## ⚠️ 注意事项

1. **串口号**: 默认 `COM8`，不同电脑可能不同（脚本会自动检测可用串口）
2. **校准阶段**: 启动后 50 帧内请移开磁铁，让系统采集环境地磁背景
3. **模型路径**: 确保 `results/magnet_19mm/best_test_model.pt` 存在
4. **与 annular_magnet 模型兼容**: 使用相同的 ResNet10 结构和权重迁移方式

---

*本目录为 `annular_magnet` 的部署精简版，详细技术文档参见 `..\annular_magnet\ANNULAR_MAGNET_REPORT.md`*
