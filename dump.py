import serial

# 1. 打开串口
ser = serial.Serial('COM8', 115200, timeout=2)

# 2. 发送原始的启动指令
ser.write('Run Ascii\r\n'.encode('utf-8'))
print("[*] 正在抓取底层数据流，请稍候...\n")

# 3. 连续抓取 1500 个字节
raw_bytes = ser.read(1500)

if len(raw_bytes) == 0:
    print("[!] 警告：没有收到任何数据！请检查硬件或拔插 USB 重试。")
else:
    # 4. 打印为完美的十六进制格式
    hex_str = raw_bytes.hex().upper()
    print("--- 原始 HEX 数据 (每段4字节/1个浮点数) ---")

    # 排版打印：每 8 个字符（4字节）空一格，每行 8 个数据（32字节）
    for i in range(0, len(hex_str), 64):
        chunk = hex_str[i:i + 64]
        formatted = ' '.join([chunk[j:j + 8] for j in range(0, len(chunk), 8)])
        print(formatted)

ser.close()