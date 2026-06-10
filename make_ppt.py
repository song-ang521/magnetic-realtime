from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ── 配色 ──
BG_DARK   = RGBColor(0x1A, 0x1A, 0x2E)  # 深蓝黑
BG_CARD   = RGBColor(0x16, 0x21, 0x3E)  # 卡片背景
ACCENT    = RGBColor(0x00, 0xD2, 0xFF)  # 青蓝高亮
ACCENT2   = RGBColor(0x7B, 0x68, 0xEE)  # 紫色辅助
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
GRAY      = RGBColor(0xB0, 0xB0, 0xC0)
GREEN     = RGBColor(0x00, 0xE6, 0x76)
ORANGE    = RGBColor(0xFF, 0x9F, 0x43)

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
W = prs.slide_width
H = prs.slide_height

def add_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, width, height, fill_color, border_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = align
    return txBox

def add_bullet_list(slide, left, top, width, height, items, font_size=16, color=WHITE, spacing=Pt(6)):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = spacing
        p.level = 0
    return txBox

def add_accent_line(slide, left, top, width, color=ACCENT):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(4))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_page_number(slide, num, total):
    add_text_box(slide, Inches(12.3), Inches(7.0), Inches(0.8), Inches(0.4),
                 f"{num}/{total}", font_size=10, color=GRAY, align=PP_ALIGN.RIGHT)

TOTAL = 10

# ════════════════════════════════════════════
# Slide 1 — 封面
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_rect(slide, Inches(0), Inches(0), W, Inches(0.08), ACCENT)
add_text_box(slide, Inches(1), Inches(2.2), Inches(11), Inches(1.2),
             "基于磁场传感器的实时 6-DoF 位姿追踪系统", font_size=40, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
add_accent_line(slide, Inches(5), Inches(3.5), Inches(3.3), ACCENT)
add_text_box(slide, Inches(1), Inches(4.0), Inches(11), Inches(0.8),
             "Magnetic Real-time 6-DoF Pose Tracking System", font_size=22, color=ACCENT, align=PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(5.5), Inches(11), Inches(0.6),
             "ResNet10 深度学习  ·  5×5 磁传感器阵列  ·  串口实时推理", font_size=16, color=GRAY, align=PP_ALIGN.CENTER)
add_page_number(slide, 1, TOTAL)

# ════════════════════════════════════════════
# Slide 2 — 目录
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(4), Inches(0.8),
             "目录", font_size=32, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(1.5), ACCENT)

toc = [
    ("01", "项目背景与目标"),
    ("02", "系统整体架构"),
    ("03", "硬件：5×5 磁传感器阵列"),
    ("04", "数据采集与帧解析"),
    ("05", "地磁校准与数据预处理"),
    ("06", "模型结构：ResNet10 + DAE"),
    ("07", "6-DoF 位姿输出"),
    ("08", "实时推理流程"),
    ("09", "模型对比与演进"),
    ("10", "总结与展望"),
]
for i, (num, title) in enumerate(toc):
    y = Inches(1.8) + Inches(0.52) * i
    add_text_box(slide, Inches(1.5), y, Inches(0.8), Inches(0.45), num, font_size=22, color=ACCENT, bold=True)
    add_text_box(slide, Inches(2.4), y, Inches(8), Inches(0.45), title, font_size=20, color=WHITE)
add_page_number(slide, 2, TOTAL)

# ════════════════════════════════════════════
# Slide 3 — 项目背景与目标
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "01  项目背景与目标", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 左侧：背景
add_rect(slide, Inches(0.8), Inches(1.7), Inches(5.5), Inches(5), BG_CARD, ACCENT2)
add_text_box(slide, Inches(1.1), Inches(1.9), Inches(5), Inches(0.5),
             "项目背景", font_size=22, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(1.1), Inches(2.5), Inches(5), Inches(3.8), [
    "• 磁追踪技术在 VR/AR、医疗手术导航、工业检测等领域需求旺盛",
    "• 传统光学追踪受遮挡限制，磁场可穿透非金属介质",
    "• 核心挑战：从稀疏传感器阵列中高精度恢复 6 自由度位姿",
    "• 实时性要求：延迟 < 10ms，满足交互场景需求",
], font_size=15, color=WHITE)

# 右侧：目标
add_rect(slide, Inches(7.0), Inches(1.7), Inches(5.5), Inches(5), BG_CARD, GREEN)
add_text_box(slide, Inches(7.3), Inches(1.9), Inches(5), Inches(0.5),
             "项目目标", font_size=22, color=GREEN, bold=True)
add_bullet_list(slide, Inches(7.3), Inches(2.5), Inches(5), Inches(3.8), [
    "✓ 实现 5×5 磁传感器阵列的实时数据采集",
    "✓ 基于 ResNet10 深度网络推理 6-DoF 位姿",
    "✓ 3D 位置精度达到毫米级",
    "✓ 3D 姿态（欧拉角）精确到度级",
    "✓ 端到端延迟满足实时交互要求",
], font_size=15, color=WHITE)
add_page_number(slide, 3, TOTAL)

# ════════════════════════════════════════════
# Slide 4 — 系统整体架构
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "02  系统整体架构", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 数据流管线
blocks = [
    ("磁传感器\n5×5 阵列", ACCENT2),
    ("MCU\n数据采集", ACCENT),
    ("串口传输\n115200 bps", ORANGE),
    ("帧解析\nDEADBEEF", GREEN),
    ("地磁校准\n50帧基线", RGBColor(0xFF, 0x6B, 0x6B)),
    ("ResNet10\n位姿推理", ACCENT),
    ("6-DoF\n位姿输出", GREEN),
]
start_x = Inches(0.6)
bw = Inches(1.55)
bh = Inches(1.5)
gap = Inches(0.25)
for i, (label, color) in enumerate(blocks):
    x = start_x + (bw + gap) * i
    shape = add_rect(slide, x, Inches(2.2), bw, bh, BG_CARD, color)
    # 顶部色条
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(2.2), bw, Pt(5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    add_text_box(slide, x + Inches(0.1), Inches(2.55), bw - Inches(0.2), bh - Inches(0.3),
                 label, font_size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    # 箭头
    if i < len(blocks) - 1:
        ax = x + bw
        add_text_box(slide, ax, Inches(2.7), gap, Inches(0.4), "→", font_size=20, color=GRAY, align=PP_ALIGN.CENTER)

# 底部说明
add_rect(slide, Inches(0.8), Inches(4.5), Inches(11.7), Inches(2.5), BG_CARD)
add_text_box(slide, Inches(1.1), Inches(4.7), Inches(5), Inches(0.4),
             "关键参数", font_size=20, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(1.1), Inches(5.2), Inches(5), Inches(1.5), [
    "• 传感器数量：25 个（5 组 × 5 个）",
    "• 数据维度：75 个 float（25×3 轴 XYZ）",
    "• 帧格式：4B 帧头 + 300B 数据",
    "• 帧头标识：0xDEADBEEF",
], font_size=14, color=WHITE)

add_text_box(slide, Inches(7.3), Inches(4.7), Inches(5), Inches(0.4),
             "推理输出", font_size=20, color=GREEN, bold=True)
add_bullet_list(slide, Inches(7.3), Inches(5.2), Inches(5), Inches(1.5), [
    "• 位置 (pos)：X / Y / Z 三轴坐标（mm）",
    "• 姿态 (ori)：α / β / γ 三个欧拉角（°）",
    "• 磁场强度 (bt)：标量值",
    "• 输出频率：与串口帧率一致",
], font_size=14, color=WHITE)
add_page_number(slide, 4, TOTAL)

# ════════════════════════════════════════════
# Slide 5 — 硬件：5×5 磁传感器阵列
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "03  硬件：5×5 磁传感器阵列", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 5x5 网格可视化
grid_x_start = Inches(1.5)
grid_y_start = Inches(2.0)
cell = Inches(0.9)
for row in range(5):
    for col in range(5):
        x = grid_x_start + col * (cell + Inches(0.15))
        y = grid_y_start + row * (cell + Inches(0.15))
        shape = add_rect(slide, x, y, cell, cell, BG_CARD, ACCENT)
        idx = row * 5 + col + 1
        add_text_box(slide, x, y + Inches(0.25), cell, Inches(0.4),
                     f"S{idx}", font_size=13, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)

add_text_box(slide, Inches(1.5), Inches(6.8), Inches(5), Inches(0.4),
             "5×5 传感器平面布局（间距约 50mm，覆盖 ±100mm 区域）", font_size=12, color=GRAY, align=PP_ALIGN.CENTER)

# 右侧配置信息
add_rect(slide, Inches(7.5), Inches(1.7), Inches(5), Inches(5), BG_CARD)
add_text_box(slide, Inches(7.8), Inches(1.9), Inches(4.5), Inches(0.4),
             "传感器配置参数", font_size=20, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(7.8), Inches(2.5), Inches(4.5), Inches(4), [
    "• 传感器总数：25 个（5组×5个）",
    "• 每个传感器输出 3 轴磁场 (X, Y, Z)",
    "• 传感器量程：±800",
    "• 平面尺寸：约 200mm × 200mm",
    "• 传感器间距：约 50mm",
    "• 传感器方向：三轴正交排列",
    "  每组含 X / Y / Z 三个方向传感器",
    "• 地磁基准值：4.16×10⁻⁷",
    "• 传感器带 Z 轴偏移（0.7~1.9mm）",
    "• 配置文件：planar_default.json",
], font_size=14, color=WHITE)
add_page_number(slide, 5, TOTAL)

# ════════════════════════════════════════════
# Slide 6 — 数据采集与帧解析
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "04  数据采集与帧解析", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 帧结构图
add_rect(slide, Inches(0.8), Inches(1.8), Inches(11.7), Inches(1.8), BG_CARD)
add_text_box(slide, Inches(1.1), Inches(1.9), Inches(3), Inches(0.4),
             "二进制帧结构", font_size=20, color=ACCENT, bold=True)

# 帧头块
h_shape = add_rect(slide, Inches(1.1), Inches(2.5), Inches(2.5), Inches(0.8), ACCENT2)
add_text_box(slide, Inches(1.1), Inches(2.55), Inches(2.5), Inches(0.8),
             "0xDEADBEEF\n帧头 (4 字节)", font_size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
# 数据块
d_shape = add_rect(slide, Inches(3.8), Inches(2.5), Inches(8), Inches(0.8), RGBColor(0x1B, 0x4D, 0x3E))
add_text_box(slide, Inches(3.8), Inches(2.55), Inches(8), Inches(0.8),
             "75 × float32 数据负载 (300 字节)\n25 传感器 × 3 轴 = 75 个小端浮点数", font_size=14, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

# 解析流程
add_rect(slide, Inches(0.8), Inches(4.0), Inches(5.5), Inches(3), BG_CARD)
add_text_box(slide, Inches(1.1), Inches(4.2), Inches(5), Inches(0.4),
             "帧解析流程", font_size=20, color=ORANGE, bold=True)
add_bullet_list(slide, Inches(1.1), Inches(4.7), Inches(5), Inches(2.2), [
    "1. 后台线程持续读取串口数据到 buffer",
    "2. 在 buffer 中搜索 0xDEADBEEF 帧头",
    "3. 检查帧头后是否有完整 300 字节数据",
    "4. struct.unpack('<75f') 小端解包",
    "5. 放入 Queue(maxsize=5) 供主线程消费",
    "6. 未找到帧头时保留末尾 3 字节防截断",
], font_size=14, color=WHITE)

# 串口参数
add_rect(slide, Inches(7.0), Inches(4.0), Inches(5.5), Inches(3), BG_CARD)
add_text_box(slide, Inches(7.3), Inches(4.2), Inches(5), Inches(0.4),
             "串口通信参数", font_size=20, color=GREEN, bold=True)
add_bullet_list(slide, Inches(7.3), Inches(4.7), Inches(5), Inches(2.2), [
    "• 波特率：115200 bps",
    "• 启动指令：Run Ascii\\r\\n",
    "• 停止指令：Stop\\r\\n",
    "• 超时：1 秒",
    "• 缓冲队列深度：5 帧",
    "• 坏包容错：struct.error 静默丢弃",
], font_size=14, color=WHITE)
add_page_number(slide, 6, TOTAL)

# ════════════════════════════════════════════
# Slide 7 — 地磁校准与数据预处理
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "05  地磁校准与数据预处理", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 校准流程
add_rect(slide, Inches(0.8), Inches(1.7), Inches(5.5), Inches(5), BG_CARD)
add_text_box(slide, Inches(1.1), Inches(1.9), Inches(5), Inches(0.4),
             "动态地磁校准", font_size=20, color=RGBColor(0xFF, 0x6B, 0x6B), bold=True)
add_bullet_list(slide, Inches(1.1), Inches(2.5), Inches(5), Inches(4), [
    "1. 系统启动后，磁环需远离传感器",
    "2. 采集前 50 帧原始数据作为环境底噪",
    "3. 对 50 帧数据取均值 → geo_data 基线",
    "4. 校准完成后输出提示，开始推理",
    "5. 后续每帧数据减去 geo_data 消除地磁",
    "",
    "公式：data_clean = data - geo_data",
    "",
    "目的：消除地球磁场等环境背景干扰，",
    "      使网络输入仅包含磁环产生的信号",
], font_size=14, color=WHITE)

# 数据预处理
add_rect(slide, Inches(7.0), Inches(1.7), Inches(5.5), Inches(5), BG_CARD)
add_text_box(slide, Inches(7.3), Inches(1.9), Inches(5), Inches(0.4),
             "数据预处理流水线", font_size=20, color=GREEN, bold=True)
add_bullet_list(slide, Inches(7.3), Inches(2.5), Inches(5), Inches(4), [
    "1. 去基线：data_clean = data - geo_data",
    "",
    "2. 重塑形状：reshape(-1, 5, 5, 3)",
    "   75 → 25传感器 × 5行 × 5列 × 3轴",
    "",
    "3. 转置：transpose(0, 3, 1, 2)",
    "   (N, 5, 5, 3) → (N, 3, 5, 5)",
    "   将 3 轴磁场转为 3 通道图像",
    "",
    "4. 归一化：除以 10000.0",
    "   将数值缩放到神经网络友好范围",
    "",
    "5. 转 Tensor：torch.from_numpy().float()",
], font_size=13, color=WHITE)
add_page_number(slide, 7, TOTAL)

# ════════════════════════════════════════════
# Slide 8 — 模型结构：ResNet10 + DAE
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "06  模型结构：ResNet10 + DAE", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# DAE 模块
add_rect(slide, Inches(0.8), Inches(1.7), Inches(3.8), Inches(5), BG_CARD, ACCENT2)
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.7), Inches(3.8), Pt(5))
bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT2; bar.line.fill.background()
add_text_box(slide, Inches(1.0), Inches(1.95), Inches(3.4), Inches(0.4),
             "DAE 去噪自编码器", font_size=18, color=ACCENT2, bold=True)
add_bullet_list(slide, Inches(1.0), Inches(2.5), Inches(3.4), Inches(3.5), [
    "Conv2d(3→32, 3×3, pad=1)",
    "  ↓ ReLU",
    "Conv2d(32→64, 3×3, pad=1)",
    "  ↓ ReLU",
    "Conv2d(64→32, 3×3, pad=1)",
    "  ↓ ReLU",
    "Conv2d(32→3, 3×3, pad=1)",
    "",
    "仅在校准时激活",
    "输入→重建，学习去噪",
], font_size=13, color=WHITE)

# ResNet Backbone
add_rect(slide, Inches(5.0), Inches(1.7), Inches(3.6), Inches(5), BG_CARD, ACCENT)
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.0), Inches(1.7), Inches(3.6), Pt(5))
bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
add_text_box(slide, Inches(5.2), Inches(1.95), Inches(3.2), Inches(0.4),
             "ResNet Backbone", font_size=18, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(5.2), Inches(2.5), Inches(3.2), Inches(3.5), [
    "Conv2d(3→64, 1×1) + BN",
    "  ↓ ReLU",
    "Layer1: 2×BasicBlock (64)",
    "  5×5 → 5×5",
    "Layer2: 2×BasicBlock (128)",
    "  5×5 → 3×3 (stride=2)",
    "Layer3: 2×BasicBlock (256)",
    "  3×3 → 2×2 (stride=2)",
    "AvgPool(2×2) → 256-d",
], font_size=13, color=WHITE)

# Head
add_rect(slide, Inches(9.0), Inches(1.7), Inches(3.5), Inches(5), BG_CARD, GREEN)
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.0), Inches(1.7), Inches(3.5), Pt(5))
bar.fill.solid(); bar.fill.fore_color.rgb = GREEN; bar.line.fill.background()
add_text_box(slide, Inches(9.2), Inches(1.95), Inches(3.1), Inches(0.4),
             "预测头 Head", font_size=18, color=GREEN, bold=True)
add_bullet_list(slide, Inches(9.2), Inches(2.5), Inches(3.1), Inches(3.5), [
    "fc_pos: 256 → 3",
    "  输出 X, Y, Z 位置",
    "",
    "fc_ori1: 256 → 2 (α角)",
    "fc_ori2: 256 → 2 (β角)",
    "fc_ori3: 256 → 2 (γ角)",
    "  各做 L2 归一化",
    "",
    "fc_bt: 256 → 1",
    "  磁场强度标量",
], font_size=13, color=WHITE)
add_page_number(slide, 8, TOTAL)

# ════════════════════════════════════════════
# Slide 9 — 6-DoF 位姿输出 & 实时推理
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "07  6-DoF 位姿输出与实时推理", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 姿态解码
add_rect(slide, Inches(0.8), Inches(1.7), Inches(5.5), Inches(2.3), BG_CARD)
add_text_box(slide, Inches(1.1), Inches(1.9), Inches(5), Inches(0.4),
             "6D 姿态向量 → 欧拉角解码", font_size=20, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(1.1), Inches(2.4), Inches(5), Inches(1.5), [
    "α (Yaw)   = arctan2(ori[0], ori[1])",
    "β (Pitch) = arctan2(ori[2], ori[3])",
    "γ (Roll)  = arctan2(ori[4], ori[5]) / 2",
    "每对 2D 向量经 L2 归一化后，用 arctan2 转角",
], font_size=14, color=WHITE)

# 推理流程
add_rect(slide, Inches(7.0), Inches(1.7), Inches(5.5), Inches(2.3), BG_CARD)
add_text_box(slide, Inches(7.3), Inches(1.9), Inches(5), Inches(0.4),
             "实时推理主循环", font_size=20, color=GREEN, bold=True)
add_bullet_list(slide, Inches(7.3), Inches(2.4), Inches(5), Inches(1.5), [
    "1. 从 Queue 获取一帧 Tensor 数据",
    "2. 移至 GPU（如可用）",
    "3. torch.no_grad() 前向推理",
    "4. 解码位置 + 姿态 + 磁场强度",
    "5. 终端实时打印 6-DoF 结果",
], font_size=14, color=WHITE)

# 输出示例
add_rect(slide, Inches(0.8), Inches(4.3), Inches(11.7), Inches(1.2), RGBColor(0x0D, 0x11, 0x17))
add_text_box(slide, Inches(1.1), Inches(4.4), Inches(11), Inches(0.3),
             "终端输出示例", font_size=14, color=GRAY)
add_text_box(slide, Inches(1.1), Inches(4.8), Inches(11), Inches(0.5),
             "[实时 6-DoF] X:  12.34 mm | Y:  -5.67 mm | Z:  45.89 mm || α: 12.30° | β:  -8.45° | γ:   3.21°",
             font_size=15, color=GREEN, bold=False)

# 关键特性
add_rect(slide, Inches(0.8), Inches(5.8), Inches(3.7), Inches(1.2), BG_CARD, ACCENT)
add_text_box(slide, Inches(1.0), Inches(5.9), Inches(3.3), Inches(0.3),
             "实时性", font_size=16, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(1.0), Inches(6.3), Inches(3.3), Inches(0.6), [
    "后台线程异步读串口", "主线程无阻塞推理",
], font_size=12, color=WHITE)

add_rect(slide, Inches(4.8), Inches(5.8), Inches(3.7), Inches(1.2), BG_CARD, ORANGE)
add_text_box(slide, Inches(5.0), Inches(5.9), Inches(3.3), Inches(0.3),
             "鲁棒性", font_size=16, color=ORANGE, bold=True)
add_bullet_list(slide, Inches(5.0), Inches(6.3), Inches(3.3), Inches(0.6), [
    "帧头同步防错位", "坏包自动丢弃",
], font_size=12, color=WHITE)

add_rect(slide, Inches(8.8), Inches(5.8), Inches(3.7), Inches(1.2), BG_CARD, RGBColor(0xFF, 0x6B, 0x6B))
add_text_box(slide, Inches(9.0), Inches(5.9), Inches(3.3), Inches(0.3),
             "安全性", font_size=16, color=RGBColor(0xFF, 0x6B, 0x6B), bold=True)
add_bullet_list(slide, Inches(9.0), Inches(6.3), Inches(3.3), Inches(0.6), [
    "Ctrl+C 安全关闭串口", "发送 Stop 指令后退出",
], font_size=12, color=WHITE)
add_page_number(slide, 9, TOTAL)

# ════════════════════════════════════════════
# Slide 10 — 总结与展望
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "10  总结与展望", font_size=30, color=WHITE, bold=True)
add_accent_line(slide, Inches(0.8), Inches(1.2), Inches(2), ACCENT)

# 总结
add_rect(slide, Inches(0.8), Inches(1.7), Inches(5.5), Inches(4.5), BG_CARD, ACCENT)
add_text_box(slide, Inches(1.1), Inches(1.9), Inches(5), Inches(0.4),
             "本项目成果", font_size=20, color=ACCENT, bold=True)
add_bullet_list(slide, Inches(1.1), Inches(2.5), Inches(5), Inches(3.5), [
    "✓ 构建了完整的磁追踪实时推理系统",
    "✓ 5×5 传感器阵列通过串口高速采集",
    "✓ ResNet10 + DAE 校准的端到端位姿回归",
    "✓ 6-DoF 输出：3D 位置 + 欧拉角姿态",
    "✓ 动态地磁校准消除环境干扰",
    "✓ 二进制帧协议保证数据可靠性",
    "✓ 多线程架构实现采集与推理并行",
    "✓ 支持 GPU 加速推理",
], font_size=14, color=WHITE)

# 展望
add_rect(slide, Inches(7.0), Inches(1.7), Inches(5.5), Inches(4.5), BG_CARD, GREEN)
add_text_box(slide, Inches(7.3), Inches(1.9), Inches(5), Inches(0.4),
             "未来方向", font_size=20, color=GREEN, bold=True)
add_bullet_list(slide, Inches(7.3), Inches(2.5), Inches(5), Inches(3.5), [
    "→ 增大传感器阵列规模，提升追踪范围",
    "→ 引入时序模型（LSTM/Transformer）提升稳定性",
    "→ 多磁环同时追踪与区分",
    "→ 模型轻量化，部署到嵌入式端侧",
    "→ 3D 传感器布局，扩展 Z 轴追踪范围",
    "→ 自动校准：无需手动移开磁环",
    "→ 闭环反馈：结合 IMU 融合提升精度",
], font_size=14, color=WHITE)

# 底部致谢
add_text_box(slide, Inches(1), Inches(6.5), Inches(11), Inches(0.6),
             "感谢聆听", font_size=28, color=ACCENT, bold=True, align=PP_ALIGN.CENTER)
add_page_number(slide, 10, TOTAL)

# ── 保存 ──
output_path = r"C:\Users\songangwork.DESKTOP-E7SDGCJ\Desktop\Magnetic_Realtime_online\磁追踪系统技术汇报.pptx"
prs.save(output_path)
print(f"[OK] PPT saved: {output_path}")