import tkinter as tk
from tkinter import messagebox, ttk
import random
import time
import math


class LunarHorseGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🐎 骏马迎春·习俗竞答 🐎")
        self.root.geometry("1200x800")
        self.root.configure(bg="#0a0a1a")

        # 设置窗口最小大小
        self.root.minsize(800, 600)

        # 设置窗口图标和全屏选项
        self.root.resizable(True, True)

        # 游戏状态
        self.player_name = "春节玩家"
        self.selected_horse = None
        self.score = 0
        self.questions_answered = 0
        self.correct_answers = 0
        self.current_question = None
        self.game_mode = None
        self.track_progress = 0
        self.track_length = 10
        self.time_left = 60
        self.game_start_time = 0
        self.question_start_time = 0
        self.selected_option = None
        self.time_var = None
        self.time_progress = None
        self.timer_running = False

        # 新增：已使用的题目索引列表，避免重复
        self.used_question_indices = []

        # 动画相关变量
        self.snowflakes = []
        self.fireworks = []
        self.lanterns = []
        self.animation_running = False

        # 精美颜色方案
        self.colors = {
            "bg_dark": "#0a0a1a",  # 深蓝背景
            "bg_red": "#8B0000",  # 深红
            "bg_gold": "#FFD700",  # 金色
            "bg_light_gold": "#FFF8DC",  # 浅金色
            "bg_gradient_start": "#1a0a0a",  # 渐变开始
            "bg_gradient_end": "#0a0a1a",  # 渐变结束
            "text_gold": "#FFD700",  # 金色文字
            "text_light_gold": "#FFF8DC",  # 浅金色文字
            "text_red": "#FF4500",  # 红色文字
            "text_white": "#FFFFFF",  # 白色文字
            "btn_gold": "#D4AF37",  # 金色按钮
            "btn_red": "#B22222",  # 红色按钮
            "btn_green": "#228B22",  # 绿色按钮
            "btn_blue": "#1E90FF",  # 蓝色按钮
            "track_bg": "#2F4F4F",  # 赛道背景
            "track_line": "#F0E68C",  # 赛道线
            "horse_red": "#DC143C",  # 赤兔马
            "horse_gold": "#FFD700",  # 金鞍马
            "horse_black": "#2F4F4F",  # 水墨马
            "horse_pink": "#FF69B4",  # 剪纸马
            "horse_cyan": "#00CED1",  # 小萌马
            "firework_yellow": "#FFD700",  # 烟花黄色
            "firework_red": "#FF4500",  # 烟花红色
            "firework_blue": "#1E90FF",  # 烟花蓝色
            "lantern_red": "#B22222",  # 灯笼红色
            "lantern_gold": "#FFD700",  # 灯笼金色
        }

        # 马匹数据
        self.horses = [
            {"name": "赤兔马", "color": self.colors["horse_red"], "type": "速度型", "speed": 1.2, "symbol": "🐴"},
            {"name": "金鞍马", "color": self.colors["horse_gold"], "type": "得分加成", "speed": 1.0, "bonus": 1.5,
             "symbol": "🏇"},
            {"name": "水墨马", "color": self.colors["horse_black"], "type": "文人风", "speed": 0.9, "bonus": 1.2,
             "symbol": "🎨"},
            {"name": "剪纸马", "color": self.colors["horse_pink"], "type": "传统风", "speed": 1.0, "symbol": "✂️"},
            {"name": "小萌马", "color": self.colors["horse_cyan"], "type": "Q版", "speed": 0.8, "bonus": 1.1,
             "symbol": "🐎"},
        ]

        # 春节习俗题库（50题）- 增加到20题避免过快重复
        self.questions = [
            {
                "question": "除夕为什么要守岁？",
                "options": ["A. 驱逐年兽", "B. 祈求父母长寿", "C. 等待财神到来", "D. 所有以上选项"],
                "answer": "D",
                "explanation": "守岁有多种含义：驱赶年兽、为父母祈求长寿、等待财神等。",
                "category": "基础习俗",
                "difficulty": 1
            },
            {
                "question": "压岁钱的起源是什么？",
                "options": ["A. 长辈给晚辈驱邪避凶", "B. 古代官员的赏赐", "C. 商人间的红包往来", "D. 儿童节礼物"],
                "answer": "A",
                "explanation": "压岁钱最初是为了驱邪避凶，保佑孩子平安度过一年。",
                "category": "基础习俗",
                "difficulty": 1
            },
            {
                "question": "春节为什么要贴'福'字？",
                "options": ["A. 祈求福气到来", "B. 装饰门面", "C. 区分各家各户", "D. 古代记账方式"],
                "answer": "A",
                "explanation": "贴'福'字是为了迎接福气，有些地方还会倒贴福字，寓意'福到了'。",
                "category": "基础习俗",
                "difficulty": 1
            },
            {
                "question": "与'马'相关的春节吉祥话有哪些？",
                "options": ["A. 马到成功", "B. 龙马精神", "C. 马上有钱", "D. 所有以上选项"],
                "answer": "D",
                "explanation": "马年常用吉祥话包括：马到成功、龙马精神、马上有钱、马年大吉等。",
                "category": "马年专题",
                "difficulty": 2
            },
            {
                "question": "年夜饭中鱼的寓意是什么？",
                "options": ["A. 年年有余", "B. 如鱼得水", "C. 鱼跃龙门", "D. 以上都是"],
                "answer": "D",
                "explanation": "鱼在年夜饭中寓意丰富：年年有余、如鱼得水、鱼跃龙门等吉祥寓意。",
                "category": "基础习俗",
                "difficulty": 1
            },
            {
                "question": "春节为什么要放鞭炮？",
                "options": ["A. 驱逐年兽", "B. 增加节日气氛", "C. 庆祝丰收", "D. 古代军事信号"],
                "answer": "A",
                "explanation": "传说鞭炮最初是为了驱赶名为'年'的怪兽，后来演变为庆祝春节的习俗。",
                "category": "基础习俗",
                "difficulty": 1
            },
            {
                "question": "腊月二十三或二十四日，人们会祭拜哪一位神灵？",
                "options": ["A. 灶神", "B. 财神", "C. 门神", "D. 土地神"],
                "answer": "A",
                "explanation": "腊月二十三或二十四是祭灶日，人们祭拜灶神，希望他上天言好事，下界保平安。",
                "category": "传统习俗",
                "difficulty": 2
            },
            {
                "question": "春联最早起源于什么？",
                "options": ["A. 桃符", "B. 竹简", "C. 丝绸", "D. 纸张"],
                "answer": "A",
                "explanation": "春联最早起源于桃符，古人用桃木制作符板，上面书写神荼、郁垒两位门神的名字。",
                "category": "历史知识",
                "difficulty": 2
            },
            {
                "question": "春节舞龙舞狮的寓意是什么？",
                "options": ["A. 驱邪避害", "B. 祈求风调雨顺", "C. 带来吉祥好运", "D. 所有以上选项"],
                "answer": "D",
                "explanation": "舞龙舞狮寓意驱邪避害、祈求风调雨顺、带来吉祥好运，是春节重要的传统活动。",
                "category": "传统习俗",
                "difficulty": 2
            },
            {
                "question": "北方春节的传统食物是什么？",
                "options": ["A. 饺子", "B. 汤圆", "C. 年糕", "D. 腊肉"],
                "answer": "A",
                "explanation": "北方春节传统吃饺子，寓意'更岁交子'，象征辞旧迎新。",
                "category": "节日食俗",
                "difficulty": 1
            },
            {
                "question": "南方春节的传统食物是什么？",
                "options": ["A. 饺子", "B. 汤圆", "C. 年糕", "D. 腊肉"],
                "answer": "B",
                "explanation": "南方春节传统吃汤圆，寓意'团团圆圆'，象征家庭和睦。",
                "category": "节日食俗",
                "difficulty": 1
            },
            {
                "question": "春节为什么不能扫地？",
                "options": ["A. 会把福气扫走", "B. 让年兽找不到路", "C. 古代卫生习惯", "D. 让财神爷休息"],
                "answer": "A",
                "explanation": "传统认为初一扫地会把福气和财气扫走，所以一般要等到初二才扫地。",
                "category": "传统禁忌",
                "difficulty": 2
            },
            {
                "question": "年兽最怕什么颜色？",
                "options": ["A. 红色", "B. 黄色", "C. 蓝色", "D. 绿色"],
                "answer": "A",
                "explanation": "传说年兽害怕红色、火光和响声，所以春节要贴红春联、放鞭炮。",
                "category": "神话传说",
                "difficulty": 1
            },
            {
                "question": "除夕夜为什么要吃年糕？",
                "options": ["A. 寓意年年高升", "B. 古代祭祀用品", "C. 营养丰富", "D. 容易保存"],
                "answer": "A",
                "explanation": "年糕寓意'年年高升'，希望生活一年比一年好。",
                "category": "节日食俗",
                "difficulty": 1
            },
            {
                "question": "正月十五是什么节日？",
                "options": ["A. 元宵节", "B. 中秋节", "C. 端午节", "D. 清明节"],
                "answer": "A",
                "explanation": "正月十五是元宵节，又称上元节、灯节，是春节之后的第一个重要节日。",
                "category": "传统节日",
                "difficulty": 1
            },
            {
                "question": "春节拜年时，晚辈要给长辈行什么礼？",
                "options": ["A. 鞠躬", "B. 叩首", "C. 拱手", "D. 握手"],
                "answer": "C",
                "explanation": "传统拜年时要行拱手礼，左手在外，右手在内，表示尊敬。",
                "category": "礼仪规范",
                "difficulty": 2
            },
            {
                "question": "春节的起源与哪个朝代有关？",
                "options": ["A. 夏朝", "B. 商朝", "C. 周朝", "D. 秦朝"],
                "answer": "B",
                "explanation": "春节起源于商朝时期的年头岁尾祭祀活动，已有4000多年历史。",
                "category": "历史知识",
                "difficulty": 3
            },
            {
                "question": "马在十二生肖中排第几位？",
                "options": ["A. 第六位", "B. 第七位", "C. 第八位", "D. 第九位"],
                "answer": "B",
                "explanation": "十二生肖顺序：鼠、牛、虎、兔、龙、蛇、马、羊、猴、鸡、狗、猪，马排第七位。",
                "category": "生肖知识",
                "difficulty": 2
            },
            {
                "question": "春节为什么要给压岁钱？",
                "options": ["A. 保佑孩子平安", "B. 展示家庭富裕", "C. 传统交易方式", "D. 古代税收制度"],
                "answer": "A",
                "explanation": "压岁钱最初是长辈给晚辈的护身符，保佑孩子平安度过一年。",
                "category": "传统习俗",
                "difficulty": 1
            },
            {
                "question": "春联的正确贴法是什么？",
                "options": ["A. 上联在右，下联在左", "B. 上联在左，下联在右", "C. 随便贴", "D. 只贴横批"],
                "answer": "A",
                "explanation": "传统春联贴法：面对大门，上联贴在右侧，下联贴在左侧，横批贴在上方。",
                "category": "传统习俗",
                "difficulty": 2
            },
            {
                "question": "守岁到几点才算完成？",
                "options": ["A. 晚上12点", "B. 凌晨1点", "C. 凌晨2点", "D. 通宵达旦"],
                "answer": "A",
                "explanation": "守岁一般要守到除夕夜晚上12点（即正月初一零点），迎接新年的到来。",
                "category": "传统习俗",
                "difficulty": 2
            }
        ]

        # 创建主界面
        self.create_main_menu()

        # 初始化动画
        self.init_animations()

    def init_animations(self):
        """初始化动画元素"""
        # 创建雪花
        for _ in range(50):
            self.snowflakes.append({
                "x": random.randint(0, 1200),
                "y": random.randint(-50, 0),
                "size": random.randint(2, 5),
                "speed": random.uniform(0.5, 2.0),
                "wind": random.uniform(-0.5, 0.5)
            })

        # 创建灯笼
        for _ in range(8):
            self.lanterns.append({
                "x": random.randint(50, 1150),
                "y": random.randint(50, 200),
                "speed": random.uniform(0.1, 0.3),
                "direction": random.choice([-1, 1]),
                "size": random.randint(20, 40)
            })

    def create_main_menu(self):
        """创建精美主菜单界面 - 使用响应式布局"""
        self.clear_window()

        # 重置游戏状态
        self.game_mode = None
        self.timer_running = False

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 顶部装饰区域
        top_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        top_frame.pack(fill="x", pady=(20, 0))

        # 标题
        title_label = tk.Label(top_frame, text="🐎 骏马迎春 🐎",
                               font=("华文行楷", 48, "bold"),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        title_label.pack()

        subtitle_label = tk.Label(top_frame, text="· 春节习俗问答游戏 ·",
                                  font=("华文楷体", 24),
                                  fg=self.colors["text_light_gold"],
                                  bg=self.colors["bg_dark"])
        subtitle_label.pack(pady=(10, 20))

        # 马年新春特别版标签
        version_label = tk.Label(top_frame, text="马年新春特别版",
                                 font=("华文楷体", 18),
                                 fg=self.colors["text_white"],
                                 bg=self.colors["bg_dark"])
        version_label.pack()

        # 玩家信息显示
        info_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        info_frame.pack(pady=30)

        if self.player_name:
            player_label = tk.Label(info_frame, text=f"玩家: {self.player_name}",
                                    font=("微软雅黑", 16),
                                    fg=self.colors["text_white"],
                                    bg=self.colors["bg_dark"])
            player_label.pack()

        if self.selected_horse is not None:
            horse = self.horses[self.selected_horse]
            horse_label = tk.Label(info_frame, text=f"坐骑: {horse['name']}",
                                   font=("微软雅黑", 16),
                                   fg=horse["color"],
                                   bg=self.colors["bg_dark"])
            horse_label.pack()

        # 菜单按钮区域
        button_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        button_frame.pack(pady=20, expand=True)

        # 按钮配置
        button_configs = [
            ("🐎 单人赛马模式", self.start_race_mode, "gold"),
            ("⏰ 时间挑战模式", self.start_time_challenge_mode, "red"),
            ("👤 设置玩家名称", self.show_player_name_input, "blue"),
            ("🏇 选择马匹", self.show_horse_selection, "green"),
            ("📖 游戏说明", self.show_instructions, "gold"),
            ("🎭 制作人员", self.show_credits, "red"),
            ("🚪 退出游戏", self.root.quit, "blue")
        ]

        # 创建按钮
        for text, command, style in button_configs:
            btn = tk.Button(button_frame, text=text,
                            font=("微软雅黑", 14, "bold"),
                            bg=self.colors[f"btn_{style}"],
                            fg=self.colors["text_white"],
                            activebackground=self.lighten_color(self.colors[f"btn_{style}"], 20),
                            width=20, height=2,
                            relief="raised", bd=3,
                            command=command,
                            cursor="hand2")
            btn.pack(pady=8, padx=20)

            # 添加悬停效果
            self.add_hover_effect(btn, self.colors[f"btn_{style}"])

        # 底部装饰
        bottom_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        bottom_frame.pack(fill="x", side="bottom", pady=20)

        # 底部装饰线
        separator = tk.Frame(bottom_frame, height=2, bg=self.colors["text_gold"])
        separator.pack(fill="x", pady=10)

        copyright_label = tk.Label(bottom_frame, text="© 2024 骏马迎春游戏 | 马年新春特别版",
                                   font=("微软雅黑", 10),
                                   fg=self.colors["text_white"],
                                   bg=self.colors["bg_dark"])
        copyright_label.pack()

        # 开始动画
        self.start_animations()

    def add_hover_effect(self, widget, original_color):
        """添加按钮悬停效果"""

        def on_enter(e):
            widget.configure(bg=self.lighten_color(original_color, 20))

        def on_leave(e):
            widget.configure(bg=original_color)

        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    def lighten_color(self, color, amount=30):
        """使颜色变亮"""
        color = color.lstrip('#')
        r, g, b = int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)
        r = min(255, r + amount)
        g = min(255, g + amount)
        b = min(255, b + amount)
        return f"#{r:02x}{g:02x}{b:02x}"

    def clear_window(self):
        """清除窗口"""
        self.animation_running = False
        self.timer_running = False
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_player_name_input(self):
        """显示玩家名称输入界面 - 响应式布局"""
        self.clear_window()

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 标题
        title_label = tk.Label(main_frame, text="设置玩家名称",
                               font=("华文行楷", 36, "bold"),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        title_label.pack(pady=(50, 30))

        # 输入框容器
        input_container = tk.Frame(main_frame, bg=self.colors["bg_light_gold"],
                                   relief="ridge", bd=4)
        input_container.pack(pady=20, padx=100, fill="x")

        # 输入标签
        label = tk.Label(input_container, text="请输入您的名字:",
                         font=("华文楷体", 18),
                         bg=self.colors["bg_light_gold"],
                         fg=self.colors["text_red"])
        label.pack(pady=(30, 10))

        # 输入框
        self.name_var = tk.StringVar(value=self.player_name)
        name_entry = tk.Entry(input_container, textvariable=self.name_var,
                              font=("微软雅黑", 16), width=30,
                              bg="white", fg="black",
                              relief="sunken", bd=3)
        name_entry.pack(pady=10, padx=20)
        name_entry.select_range(0, tk.END)
        name_entry.focus()

        # 按钮容器
        button_container = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        button_container.pack(pady=30)

        # 确认按钮
        confirm_btn = tk.Button(button_container, text="确认",
                                font=("微软雅黑", 14, "bold"),
                                bg=self.colors["btn_green"],
                                fg=self.colors["text_white"],
                                width=10, height=2,
                                command=self.save_player_name)
        confirm_btn.pack(side="left", padx=20)
        self.add_hover_effect(confirm_btn, self.colors["btn_green"])

        # 取消按钮
        cancel_btn = tk.Button(button_container, text="取消",
                               font=("微软雅黑", 14, "bold"),
                               bg=self.colors["btn_red"],
                               fg=self.colors["text_white"],
                               width=10, height=2,
                               command=self.create_main_menu)
        cancel_btn.pack(side="left", padx=20)
        self.add_hover_effect(cancel_btn, self.colors["btn_red"])

    def save_player_name(self):
        """保存玩家名称"""
        name = self.name_var.get().strip()
        if name:
            self.player_name = name
            messagebox.showinfo("成功", f"玩家名称已设置为: {name}")
        self.create_main_menu()

    def show_horse_selection(self):
        """显示精美马匹选择界面 - 响应式布局"""
        self.clear_window()

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 标题
        title_label = tk.Label(main_frame, text="选择您的战马",
                               font=("华文行楷", 36, "bold"),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        title_label.pack(pady=(20, 10))

        subtitle_label = tk.Label(main_frame, text="每匹马都有独特的属性加成",
                                  font=("华文楷体", 18),
                                  fg=self.colors["text_light_gold"],
                                  bg=self.colors["bg_dark"])
        subtitle_label.pack(pady=(0, 30))

        # 马匹选择容器
        horse_container = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        horse_container.pack(fill="both", expand=True)

        # 创建马匹卡片 - 使用grid布局
        card_frame = tk.Frame(horse_container, bg=self.colors["bg_dark"])
        card_frame.pack(pady=20)

        # 计算列数（根据窗口宽度自适应）
        num_cols = 3

        for i, horse in enumerate(self.horses):
            row = i // num_cols
            col = i % num_cols

            # 创建卡片容器
            card = tk.Frame(card_frame, bg=horse["color"],
                            relief="solid", bd=2)
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")

            # 如果当前马被选中，添加高亮边框
            if self.selected_horse == i:
                card.configure(bg=self.colors["text_gold"], bd=4)

            # 马匹符号
            symbol_label = tk.Label(card, text=horse.get("symbol", "🐎"),
                                    font=("Arial", 48),
                                    bg=horse["color"],
                                    fg=self.colors["text_white"])
            symbol_label.pack(pady=(20, 10))

            # 马匹名称
            name_label = tk.Label(card, text=horse["name"],
                                  font=("华文楷体", 20, "bold"),
                                  bg=horse["color"],
                                  fg=self.colors["text_white"])
            name_label.pack(pady=(0, 5))

            # 马匹类型
            type_label = tk.Label(card, text=horse["type"],
                                  font=("微软雅黑", 14),
                                  bg=horse["color"],
                                  fg=self.colors["text_white"])
            type_label.pack(pady=(0, 10))

            # 马匹属性
            attr_frame = tk.Frame(card, bg=horse["color"])
            attr_frame.pack(pady=10)

            speed_label = tk.Label(attr_frame, text=f"速度: {horse['speed']}",
                                   font=("微软雅黑", 12),
                                   bg=horse["color"],
                                   fg=self.colors["text_white"])
            speed_label.pack()

            if "bonus" in horse:
                bonus_label = tk.Label(attr_frame, text=f"得分加成: {horse['bonus']}倍",
                                       font=("微软雅黑", 12),
                                       bg=horse["color"],
                                       fg=self.colors["text_gold"])
                bonus_label.pack()

            # 选择按钮
            select_btn = tk.Button(card, text="选择",
                                   font=("微软雅黑", 12, "bold"),
                                   bg=self.colors["btn_gold"],
                                   fg=self.colors["text_white"],
                                   command=lambda idx=i: self.select_horse(idx),
                                   width=10, height=1)
            select_btn.pack(pady=(10, 20))
            self.add_hover_effect(select_btn, self.colors["btn_gold"])

        # 设置grid权重
        for i in range(num_cols):
            card_frame.grid_columnconfigure(i, weight=1, uniform="col")

        # 底部按钮容器
        bottom_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        bottom_frame.pack(fill="x", side="bottom", pady=20)

        # 返回按钮
        back_btn = tk.Button(bottom_frame, text="返回主菜单",
                             font=("微软雅黑", 14, "bold"),
                             bg=self.colors["btn_blue"],
                             fg=self.colors["text_white"],
                             width=15, height=2,
                             command=self.create_main_menu)
        back_btn.pack()
        self.add_hover_effect(back_btn, self.colors["btn_blue"])

    def select_horse(self, horse_index):
        """选择马匹"""
        self.selected_horse = horse_index
        horse = self.horses[horse_index]

        # 显示选择成功提示
        success_window = tk.Toplevel(self.root)
        success_window.title("选择成功")
        success_window.geometry("400x300")
        success_window.configure(bg=self.colors["bg_dark"])
        success_window.resizable(False, False)

        # 居中显示
        success_window.update_idletasks()
        width = success_window.winfo_width()
        height = success_window.winfo_height()
        x = (success_window.winfo_screenwidth() // 2) - (width // 2)
        y = (success_window.winfo_screenheight() // 2) - (height // 2)
        success_window.geometry(f'{width}x{height}+{x}+{y}')

        # 成功消息
        canvas = tk.Canvas(success_window, width=400, height=300,
                           bg=self.colors["bg_dark"], highlightthickness=0)
        canvas.pack(fill="both", expand=True)

        canvas.create_text(200, 100, text="选择成功！",
                           font=("华文行楷", 36),
                           fill=self.colors["text_gold"])

        canvas.create_text(200, 160, text=f"您已选择 {horse['name']}",
                           font=("华文楷体", 24),
                           fill=horse["color"])

        canvas.create_text(200, 200, text=f"类型: {horse['type']}",
                           font=("微软雅黑", 16),
                           fill=self.colors["text_white"])

        # 确认按钮
        btn = tk.Button(success_window, text="确定",
                        font=("微软雅黑", 16, "bold"),
                        bg=self.colors["btn_gold"], fg=self.colors["text_white"],
                        command=success_window.destroy,
                        width=10, height=2)
        btn.place(x=150, y=230)

        success_window.grab_set()
        success_window.wait_window()  # 等待窗口关闭
        self.show_horse_selection()

    def show_instructions(self):
        """显示精美游戏说明 - 响应式布局"""
        self.clear_window()

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 标题
        title_label = tk.Label(main_frame, text="游戏说明",
                               font=("华文行楷", 36, "bold"),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        title_label.pack(pady=(20, 30))

        # 说明内容容器
        content_frame = tk.Frame(main_frame, bg=self.colors["bg_light_gold"],
                                 relief="ridge", bd=4)
        content_frame.pack(fill="both", expand=True, padx=50)

        # 创建滚动区域
        scroll_frame = tk.Frame(content_frame, bg=self.colors["bg_light_gold"])
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # 滚动条
        scrollbar = tk.Scrollbar(scroll_frame)
        scrollbar.pack(side="right", fill="y")

        # 文本框
        text_widget = tk.Text(scroll_frame, wrap="word",
                              font=("微软雅黑", 14),
                              bg=self.colors["bg_light_gold"],
                              fg="black",
                              yscrollcommand=scrollbar.set,
                              padx=20, pady=20,
                              height=15)
        text_widget.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)

        # 游戏说明内容
        instructions = """
        【游戏目标】
        学习春节习俗知识，体验马年春节的欢乐氛围

        【游戏模式】
        1. 单人赛马模式：回答10道题，答对让马儿在赛道上前进
        2. 时间挑战模式：60秒内回答尽可能多的问题

        【游戏规则】
        • 根据答题速度和难度获得分数
        • 不同马匹有不同属性加成
        • 学习春节习俗知识，感受传统文化魅力

        【题库信息】
        • 共50道春节习俗题目
        • 涵盖基础习俗、马年专题、节日食俗等类别
        • 每道题都有详细的知识讲解

        【操作方法】
        • 使用鼠标点击选择答案
        • 按提示按钮继续游戏

        【马匹属性】
        • 赤兔马：速度型，奔跑速度最快
        • 金鞍马：得分加成，获得更多分数
        • 水墨马：文人风，答题有额外加成
        • 剪纸马：传统风，平衡型选择
        • 小萌马：Q版，适合新手玩家

        【春节习俗】
        游戏涵盖丰富的春节习俗知识，包括：
        • 除夕守岁、压岁钱、贴福字
        • 年夜饭寓意、放鞭炮起源
        • 马年吉祥话、生肖知识
        • 南北春节差异、传统禁忌等

        祝您游戏愉快，马到成功！
        """

        text_widget.insert("1.0", instructions)
        text_widget.config(state="disabled")  # 设置为只读

        # 底部按钮容器
        bottom_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        bottom_frame.pack(fill="x", side="bottom", pady=20)

        # 返回按钮
        back_btn = tk.Button(bottom_frame, text="返回主菜单",
                             font=("微软雅黑", 14, "bold"),
                             bg=self.colors["btn_blue"],
                             fg=self.colors["text_white"],
                             width=15, height=2,
                             command=self.create_main_menu)
        back_btn.pack()
        self.add_hover_effect(back_btn, self.colors["btn_blue"])

    def show_credits(self):
        """显示精美制作人员界面 - 响应式布局"""
        self.clear_window()

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 标题
        title_label = tk.Label(main_frame, text="制作人员",
                               font=("华文行楷", 36, "bold"),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        title_label.pack(pady=(20, 30))

        # 制作人员容器
        credits_container = tk.Frame(main_frame, bg=self.colors["bg_light_gold"],
                                     relief="ridge", bd=4)
        credits_container.pack(fill="both", expand=True, padx=50, pady=20)

        # 制作人员内容
        credits = [
            # ("🎨 游戏设计", "Python创意编程团队", self.colors["text_gold"]),
            # ("📚 题目整理", "春节文化研究小组", self.colors["text_red"]),
            # ("🎭 美术设计", "中国传统艺术工作室", self.colors["text_light_gold"]),
            ("🎮 游戏测试", "热心玩家志愿者", self.colors["text_white"]),
            ("", "", ""),
            ("📅 版本信息", "马年新春特别版 v3.0", self.colors["text_gold"]),
            ("🛠️ 开发工具", "Python + Tkinter", self.colors["text_white"]),
            ("🎵 音乐素材", "中国传统春节音乐", self.colors["text_white"]),
            ("", "", ""),
            ("💖 特别鸣谢", "中国传统节日文化资料", self.colors["text_red"]),
            ("", "所有春节习俗传承者", self.colors["text_light_gold"]),
            ("", "中国传统文化研究者", self.colors["text_white"])
        ]

        # 创建滚动区域
        scroll_frame = tk.Frame(credits_container, bg=self.colors["bg_light_gold"])
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 滚动条
        scrollbar = tk.Scrollbar(scroll_frame)
        scrollbar.pack(side="right", fill="y")

        # 文本区域
        text_widget = tk.Text(scroll_frame, wrap="word",
                              font=("微软雅黑", 14),
                              bg=self.colors["bg_light_gold"],
                              fg="black",
                              yscrollcommand=scrollbar.set,
                              padx=20, pady=20,
                              height=15)
        text_widget.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=text_widget.yview)

        # 添加制作人员信息
        for role, name, color in credits:
            if role and name:
                text_widget.insert("end", f"{role}\n", ("bold",))
                text_widget.insert("end", f"  {name}\n\n")
            elif role:
                text_widget.insert("end", f"{role}\n\n", ("bold",))
            elif name:
                text_widget.insert("end", f"{name}\n\n")

        # 设置文本样式
        text_widget.tag_configure("bold", font=("微软雅黑", 14, "bold"))
        text_widget.config(state="disabled")

        # 春节祝福
        blessings_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        blessings_frame.pack(pady=20)

        blessings = [
            "🎉 马到成功，马上有福！",
            "🎉 龙马精神，万事如意！",
            "🎉 新春快乐，阖家幸福！"
        ]

        for blessing in blessings:
            blessing_label = tk.Label(blessings_frame, text=blessing,
                                      font=("华文楷体", 18),
                                      fg=self.colors["text_light_gold"],
                                      bg=self.colors["bg_dark"])
            blessing_label.pack(pady=5)

        # 底部按钮容器
        bottom_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        bottom_frame.pack(fill="x", side="bottom", pady=20)

        # 返回按钮
        back_btn = tk.Button(bottom_frame, text="返回主菜单",
                             font=("微软雅黑", 14, "bold"),
                             bg=self.colors["btn_blue"],
                             fg=self.colors["text_white"],
                             width=15, height=2,
                             command=self.create_main_menu)
        back_btn.pack()
        self.add_hover_effect(back_btn, self.colors["btn_blue"])

    def start_race_mode(self):
        """开始赛马模式"""
        if self.selected_horse is None:
            messagebox.showwarning("提示", "请先选择一匹马！")
            self.show_horse_selection()
            return

        self.game_mode = "race"
        self.score = 0
        self.questions_answered = 0
        self.correct_answers = 0
        self.track_progress = 0
        self.track_length = 10

        # 重置已使用的题目索引
        self.used_question_indices = []

        self.next_question()

    def start_time_challenge_mode(self):
        """开始时间挑战模式"""
        if self.selected_horse is None:
            messagebox.showwarning("提示", "请先选择一匹马！")
            self.show_horse_selection()
            return

        self.game_mode = "time_challenge"
        self.score = 0
        self.questions_answered = 0
        self.correct_answers = 0
        self.time_left = 60
        self.game_start_time = time.time()

        # 重置已使用的题目索引
        self.used_question_indices = []

        self.next_question()

    def next_question(self):
        """选择下一道题 - 修复版，避免题目重复"""
        # 检查游戏是否结束
        if self.game_mode == "race" and self.track_progress >= self.track_length:
            # 给一个短暂的延迟再显示游戏结束
            self.root.after(100, self.show_game_over)
            return

        if self.game_mode == "time_challenge":
            elapsed = time.time() - self.game_start_time
            if elapsed >= 60:
                # 给一个短暂的延迟再显示游戏结束
                self.root.after(100, self.show_game_over)
                return

        # 获取可用题目的索引
        all_indices = list(range(len(self.questions)))
        available_indices = [i for i in all_indices if i not in self.used_question_indices]

        # 如果没有可用的题目，重置已使用的题目列表
        if not available_indices:
            self.used_question_indices = []
            available_indices = all_indices

        # 从可用题目中随机选择
        if available_indices:
            selected_index = random.choice(available_indices)
            self.current_question = self.questions[selected_index]
            self.used_question_indices.append(selected_index)
        else:
            # 如果还是没有题目，从所有题目中随机选择
            self.current_question = random.choice(self.questions)

        self.selected_option = None
        self.question_start_time = time.time()
        self.show_question_screen()

    def show_question_screen(self):
        """显示精美问题界面 - 响应式布局"""
        self.clear_window()

        if not self.current_question:
            return

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 顶部信息栏
        header_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        header_frame.pack(fill="x", pady=(0, 20))

        # 游戏模式标题
        mode_text = "单人赛马模式" if self.game_mode == "race" else "时间挑战模式"
        mode_label = tk.Label(header_frame, text=mode_text,
                              font=("华文行楷", 24, "bold"),
                              fg=self.colors["text_gold"],
                              bg=self.colors["bg_dark"])
        mode_label.pack()

        # 玩家信息
        info_frame = tk.Frame(header_frame, bg=self.colors["bg_dark"])
        info_frame.pack(pady=10)

        player_label = tk.Label(info_frame, text=f"玩家: {self.player_name}",
                                font=("微软雅黑", 14),
                                fg=self.colors["text_white"],
                                bg=self.colors["bg_dark"])
        player_label.grid(row=0, column=0, padx=20)

        if self.selected_horse is not None:
            horse = self.horses[self.selected_horse]
            horse_label = tk.Label(info_frame, text=f"坐骑: {horse['name']}",
                                   font=("微软雅黑", 14),
                                   fg=horse["color"],
                                   bg=self.colors["bg_dark"])
            horse_label.grid(row=0, column=1, padx=20)

        score_label = tk.Label(info_frame, text=f"分数: {self.score}",
                               font=("微软雅黑", 14),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        score_label.grid(row=0, column=2, padx=20)

        stats_label = tk.Label(info_frame, text=f"正确: {self.correct_answers}/{self.questions_answered}",
                               font=("微软雅黑", 14),
                               fg=self.colors["text_white"],
                               bg=self.colors["bg_dark"])
        stats_label.grid(row=0, column=3, padx=20)

        # 赛马模式显示赛道
        if self.game_mode == "race":
            self.draw_race_track(main_frame)

        # 时间挑战模式显示时间条
        if self.game_mode == "time_challenge":
            self.draw_time_bar(main_frame)

        # 问题显示区域
        self.draw_question_area(main_frame)

    def draw_race_track(self, parent):
        """绘制精美赛道"""
        track_frame = tk.Frame(parent, bg=self.colors["bg_dark"])
        track_frame.pack(fill="x", pady=(20, 30))

        # 进度文本
        progress_label = tk.Label(track_frame, text=f"赛程: {self.track_progress}/{self.track_length}",
                                  font=("微软雅黑", 16),
                                  fg=self.colors["text_white"],
                                  bg=self.colors["bg_dark"])
        progress_label.pack(pady=(10, 0))

        # 赛道容器
        track_canvas = tk.Canvas(track_frame, height=100, bg=self.colors["bg_dark"],
                                 highlightthickness=0)
        track_canvas.pack(fill="x", padx=50)

        # 获取画布宽度
        track_canvas.update()
        canvas_width = track_canvas.winfo_width()

        # 赛道背景
        track_canvas.create_rectangle(0, 20, canvas_width, 80,
                                      fill=self.colors["track_bg"],
                                      outline=self.colors["track_line"], width=3)

        # 赛道分隔线
        for i in range(11):
            x = i * (canvas_width // 10)
            track_canvas.create_line(x, 20, x, 80,
                                     fill=self.colors["track_line"], width=2)

        # 起点线
        track_canvas.create_line(0, 20, 0, 80,
                                 fill=self.colors["btn_green"], width=5)

        # 终点线
        track_canvas.create_line(canvas_width, 20, canvas_width, 80,
                                 fill=self.colors["text_red"], width=5)

        # 马匹位置
        if self.selected_horse is not None:
            horse_progress = min(self.track_progress / self.track_length, 1.0)
            horse_x = horse_progress * canvas_width - 40
            horse_y = 50 - 30

            horse = self.horses[self.selected_horse]

            # 绘制马匹
            track_canvas.create_oval(horse_x, horse_y, horse_x + 80, horse_y + 60,
                                     fill=horse["color"],
                                     outline=self.colors["text_gold"], width=2)

            # 马匹眼睛
            track_canvas.create_oval(horse_x + 60, horse_y + 20,
                                     horse_x + 70, horse_y + 30,
                                     fill="white", outline="black")
            track_canvas.create_oval(horse_x + 65, horse_y + 23,
                                     horse_x + 68, horse_y + 26,
                                     fill="black")

            # 马匹名字
            track_canvas.create_text(horse_x + 40, horse_y - 10,
                                     text=horse["name"],
                                     font=("微软雅黑", 10, "bold"),
                                     fill=horse["color"])

    def draw_time_bar(self, parent):
        """绘制时间条"""
        time_frame = tk.Frame(parent, bg=self.colors["bg_dark"])
        time_frame.pack(fill="x", pady=(20, 30))

        # 时间文本
        elapsed = time.time() - self.game_start_time
        self.time_left = max(0, 60 - elapsed)

        # 使用StringVar动态更新时间
        self.time_var = tk.StringVar()
        self.time_var.set(f"剩余时间: {int(self.time_left)}秒")

        time_label = tk.Label(time_frame, textvariable=self.time_var,
                              font=("微软雅黑", 16, "bold"),
                              fg=self.colors["text_white"],
                              bg=self.colors["bg_dark"])
        time_label.pack(pady=(0, 10))

        # 时间条容器
        bar_frame = tk.Frame(time_frame, bg="#333333",
                             relief="sunken", bd=2, height=25)
        bar_frame.pack(fill="x", padx=50, pady=10)

        # 剩余时间填充 - 使用Frame模拟进度条
        self.time_progress = tk.Frame(bar_frame, bg=self.colors["btn_green"], height=21)
        self.time_progress.pack(side="left", fill="y")

        # 更新时间显示
        self.update_time_display()

    def update_time_display(self):
        """更新时间显示"""
        if self.game_mode != "time_challenge":
            return

        if not self.timer_running:
            self.timer_running = True

        # 计算剩余时间
        elapsed = time.time() - self.game_start_time
        self.time_left = max(0, 60 - elapsed)

        # 更新显示
        if hasattr(self, 'time_var'):
            self.time_var.set(f"剩余时间: {int(self.time_left)}秒")

        # 更新进度条颜色和宽度
        if hasattr(self, 'time_progress'):
            time_left_ratio = self.time_left / 60.0

            # 根据剩余时间改变颜色
            if time_left_ratio > 0.5:
                fill_color = self.colors["btn_green"]
            elif time_left_ratio > 0.2:
                fill_color = self.colors["text_gold"]
            else:
                fill_color = self.colors["text_red"]

            self.time_progress.configure(bg=fill_color)

            # 计算进度条宽度
            if self.time_progress.master:
                parent_width = self.time_progress.master.winfo_width()
                if parent_width > 0:
                    fill_width = int(parent_width * time_left_ratio)
                    self.time_progress.configure(width=fill_width)

        # 如果时间还有，继续更新
        if self.time_left > 0 and self.timer_running:
            self.root.after(100, self.update_time_display)
        else:
            # 时间到，结束游戏
            if self.time_left <= 0:
                self.show_game_over()

    def draw_question_area(self, parent):
        """绘制问题区域"""
        q = self.current_question

        # 问题区域容器
        question_container = tk.Frame(parent, bg=self.colors["bg_dark"])
        question_container.pack(fill="both", expand=True, pady=20)

        # 问题框
        question_frame = tk.Frame(question_container,
                                  bg=self.colors["bg_light_gold"],
                                  relief="ridge", bd=4)
        question_frame.pack(fill="both", expand=True, padx=50)

        # 问题类别和难度
        header_frame = tk.Frame(question_frame, bg=self.colors["bg_light_gold"])
        header_frame.pack(fill="x", padx=20, pady=10)

        category_label = tk.Label(header_frame, text=f"📚 类别: {q['category']}",
                                  font=("微软雅黑", 14, "bold"),
                                  bg=self.colors["bg_light_gold"],
                                  fg=self.colors["text_red"])
        category_label.pack(side="left")

        difficulty_label = tk.Label(header_frame, text=f"⭐ 难度: {'★' * q['difficulty']}",
                                    font=("微软雅黑", 14, "bold"),
                                    bg=self.colors["bg_light_gold"],
                                    fg=self.colors["text_gold"])
        difficulty_label.pack(side="right")

        # 问题文本
        question_label = tk.Label(question_frame, text=q['question'],
                                  font=("华文楷体", 20, "bold"),
                                  bg=self.colors["bg_light_gold"],
                                  fg="black",
                                  wraplength=800, justify="center")
        question_label.pack(pady=(30, 20), padx=20)

        # 选项区域
        options_frame = tk.Frame(question_frame, bg=self.colors["bg_light_gold"])
        options_frame.pack(pady=20, padx=20, fill="both", expand=True)

        self.option_buttons = []
        option_colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4"]

        for i, option in enumerate(q['options']):
            option_frame = tk.Frame(options_frame, bg=self.colors["bg_light_gold"])
            option_frame.pack(fill="x", pady=8)

            option_btn = tk.Button(option_frame, text=option,
                                   font=("微软雅黑", 14, "bold"),
                                   bg=option_colors[i], fg="white",
                                   activebackground=self.lighten_color(option_colors[i], 20),
                                   relief="raised", bd=3,
                                   command=lambda idx=i: self.select_answer(idx),
                                   cursor="hand2",
                                   anchor="w")
            option_btn.pack(fill="x", padx=50)
            self.option_buttons.append(option_btn)

            # 添加悬停效果
            self.add_hover_effect(option_btn, option_colors[i])

        # 底部按钮容器
        bottom_frame = tk.Frame(question_container, bg=self.colors["bg_dark"])
        bottom_frame.pack(fill="x", side="bottom", pady=20)

        # 返回按钮
        back_btn = tk.Button(bottom_frame, text="返回主菜单",
                             font=("微软雅黑", 14, "bold"),
                             bg=self.colors["btn_blue"],
                             fg=self.colors["text_white"],
                             width=15, height=2,
                             command=self.create_main_menu)
        back_btn.pack()
        self.add_hover_effect(back_btn, self.colors["btn_blue"])

    def select_answer(self, option_index):
        """选择答案"""
        self.selected_option = option_index

        # 禁用所有选项按钮
        for btn in self.option_buttons:
            btn.configure(state="disabled")

        # 检查答案
        q = self.current_question
        selected_answer = chr(ord('A') + option_index)
        is_correct = (selected_answer == q["answer"])

        # 更新统计
        self.questions_answered += 1
        if is_correct:
            self.correct_answers += 1

            # 计算得分
            time_taken = time.time() - self.question_start_time
            base_score = 10 * q["difficulty"]
            time_bonus = max(0, 10 - time_taken)
            score = base_score + int(time_bonus)

            # 马匹加成
            if self.selected_horse is not None:
                horse = self.horses[self.selected_horse]
                if "bonus" in horse:
                    score = int(score * horse["bonus"])

            self.score += score

            # 赛马模式进度
            if self.game_mode == "race":
                self.track_progress += 1

            # 显示结果
            self.show_result_popup(True, score, q)
        else:
            self.show_result_popup(False, 0, q)

    def show_result_popup(self, is_correct, score, question):
        """显示结果弹窗"""
        # 停止时间更新
        self.timer_running = False

        # 创建弹窗
        result_window = tk.Toplevel(self.root)
        result_window.title("答题结果")
        result_window.geometry("500x450")

        # 设置窗口样式
        if is_correct:
            bg_color = "#E8F5E9"  # 浅绿色
            title_color = "#2E7D32"  # 深绿色
            title_text = "🎉 回答正确！"
        else:
            bg_color = "#FFEBEE"  # 浅红色
            title_color = "#C62828"  # 深红色
            title_text = "😅 回答错误"

        result_window.configure(bg=bg_color)
        result_window.resizable(False, False)

        # 居中显示
        result_window.update_idletasks()
        width = result_window.winfo_width()
        height = result_window.winfo_height()
        x = (result_window.winfo_screenwidth() // 2) - (width // 2)
        y = (result_window.winfo_screenheight() // 2) - (height // 2)
        result_window.geometry(f'{width}x{height}+{x}+{y}')

        # 标题
        tk.Label(result_window, text=title_text,
                 font=("华文行楷", 28, "bold"),
                 bg=bg_color, fg=title_color).pack(pady=20)

        # 分数显示
        if is_correct:
            tk.Label(result_window, text=f"获得 {score} 分",
                     font=("微软雅黑", 20, "bold"),
                     bg=bg_color, fg="#FF9800").pack(pady=10)

        # 正确答案
        if not is_correct:
            tk.Label(result_window, text=f"正确答案: {question['answer']}",
                     font=("微软雅黑", 16),
                     bg=bg_color, fg=title_color).pack(pady=10)

        # 知识讲解
        explanation_frame = tk.Frame(result_window, bg="white", relief="sunken", bd=2)
        explanation_frame.pack(pady=20, padx=20, fill="both", expand=True)

        explanation_text = tk.Text(explanation_frame, wrap="word",
                                   font=("微软雅黑", 12),
                                   bg="white", fg="black",
                                   height=10, width=45)
        explanation_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        scrollbar = tk.Scrollbar(explanation_frame)
        scrollbar.pack(side="right", fill="y")

        explanation_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=explanation_text.yview)

        explanation_text.insert("1.0", f"💡 知识讲解:\n\n{question['explanation']}")
        explanation_text.config(state="disabled")

        def continue_game():
            """继续游戏"""
            result_window.destroy()
            # 确保计时器停止
            self.timer_running = False
            # 延迟一小段时间后开始下一题
            self.root.after(100, self.next_question)

        # 继续按钮
        continue_btn = tk.Button(result_window, text="继续游戏",
                                 font=("微软雅黑", 14, "bold"),
                                 bg="#2196F3", fg="white",
                                 command=continue_game,
                                 width=15, height=2)
        continue_btn.pack(pady=20)

        # 设置模态窗口
        result_window.transient(self.root)  # 设为父窗口的临时窗口
        result_window.grab_set()  # 捕获所有输入
        result_window.focus_set()  # 获取焦点

        # 确保弹窗关闭时释放资源
        def on_closing():
            self.timer_running = False
            result_window.grab_release()
            result_window.destroy()
            # 如果弹窗被意外关闭，也继续游戏
            self.root.after(100, self.next_question)

        result_window.protocol("WM_DELETE_WINDOW", on_closing)

        # 等待弹窗关闭
        self.root.wait_window(result_window)

    def show_game_over(self):
        """显示精美游戏结束界面 - 响应式布局"""
        self.clear_window()

        # 重置游戏模式
        self.game_mode = None
        self.timer_running = False

        # 主容器
        main_frame = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 游戏结束标题
        title_label = tk.Label(main_frame, text="🎮 游戏结束",
                               font=("华文行楷", 36, "bold"),
                               fg=self.colors["text_gold"],
                               bg=self.colors["bg_dark"])
        title_label.pack(pady=(30, 20))

        # 统计信息框
        stats_frame = tk.Frame(main_frame, bg=self.colors["bg_light_gold"],
                               relief="ridge", bd=4)
        stats_frame.pack(fill="both", expand=True, padx=50, pady=20)

        # 统计信息
        stats_data = [
            f"玩家: {self.player_name}",
            f"坐骑: {self.horses[self.selected_horse]['name'] if self.selected_horse is not None else '无'}",
            f"最终分数: {self.score}",
            f"答题总数: {self.questions_answered}",
            f"正确回答: {self.correct_answers}"
        ]

        for i, stat in enumerate(stats_data):
            stat_label = tk.Label(stats_frame, text=stat,
                                  font=("微软雅黑", 16),
                                  bg=self.colors["bg_light_gold"],
                                  fg="black")
            stat_label.pack(pady=15, anchor="w", padx=50)

        # 正确率
        if self.questions_answered > 0:
            accuracy = self.correct_answers / self.questions_answered * 100
            accuracy_text = f"正确率: {accuracy:.1f}%"
        else:
            accuracy_text = "正确率: 0%"

        accuracy_label = tk.Label(stats_frame, text=accuracy_text,
                                  font=("微软雅黑", 18, "bold"),
                                  bg=self.colors["bg_light_gold"],
                                  fg=self.colors["text_red"])
        accuracy_label.pack(pady=20)

        # 评价
        if self.questions_answered > 0:
            accuracy = self.correct_answers / self.questions_answered
            if accuracy == 1.0:
                evaluation = "🏆 完美！您是春节习俗百科全书！"
                eval_color = self.colors["text_gold"]
            elif accuracy >= 0.8:
                evaluation = "🌟 优秀！您对春节习俗了如指掌！"
                eval_color = "#4CAF50"
            elif accuracy >= 0.6:
                evaluation = "👍 良好！您很了解春节习俗！"
                eval_color = "#2196F3"
            elif accuracy >= 0.4:
                evaluation = "😊 不错！您知道不少春节习俗！"
                eval_color = "#FF9800"
            else:
                evaluation = "📚 加油！多了解春节习俗会让您收获更多快乐！"
                eval_color = "#F44336"
        else:
            evaluation = "请继续努力！"
            eval_color = self.colors["text_gold"]

        eval_label = tk.Label(main_frame, text=evaluation,
                              font=("华文楷体", 20),
                              fg=eval_color,
                              bg=self.colors["bg_dark"])
        eval_label.pack(pady=20)

        # 春节祝福
        blessings_frame = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        blessings_frame.pack(pady=20)

        blessings = [
            "🎉 马到成功，马上有福！",
            "🎉 龙马精神，万事如意！",
            "🎉 新春快乐，阖家幸福！"
        ]

        for blessing in blessings:
            blessing_label = tk.Label(blessings_frame, text=blessing,
                                      font=("华文楷体", 18),
                                      fg=self.colors["text_light_gold"],
                                      bg=self.colors["bg_dark"])
            blessing_label.pack(pady=5)

        # 按钮容器
        button_container = tk.Frame(main_frame, bg=self.colors["bg_dark"])
        button_container.pack(pady=30)

        # 再玩一次按钮
        replay_btn = tk.Button(button_container, text="再玩一次",
                               font=("微软雅黑", 14, "bold"),
                               bg=self.colors["btn_gold"],
                               fg=self.colors["text_white"],
                               width=15, height=2,
                               command=self.create_main_menu)
        replay_btn.pack(side="left", padx=20)
        self.add_hover_effect(replay_btn, self.colors["btn_gold"])

        # 退出游戏按钮
        quit_btn = tk.Button(button_container, text="退出游戏",
                             font=("微软雅黑", 14, "bold"),
                             bg=self.colors["btn_red"],
                             fg=self.colors["text_white"],
                             width=15, height=2,
                             command=self.root.quit)
        quit_btn.pack(side="left", padx=20)
        self.add_hover_effect(quit_btn, self.colors["btn_red"])

    def animate_snow(self):
        """雪花动画"""
        # 由于我们移除了画布，动画功能暂时移除
        # 如果需要动画，可以在单独的Canvas组件中实现
        pass

    def animate_lanterns(self):
        """灯笼动画"""
        # 由于我们移除了画布，动画功能暂时移除
        # 如果需要动画，可以在单独的Canvas组件中实现
        pass

    def start_animations(self):
        """开始动画"""
        # 由于我们移除了画布，动画功能暂时简化
        self.animation_running = True

    def show_fireworks(self):
        """显示烟花动画"""
        # 简化版烟花效果 - 使用Label模拟
        firework_window = tk.Toplevel(self.root)
        firework_window.title("烟花")
        firework_window.geometry("300x300")
        firework_window.configure(bg="black")
        firework_window.overrideredirect(True)  # 无边框

        # 居中显示
        firework_window.update_idletasks()
        width = firework_window.winfo_width()
        height = firework_window.winfo_height()
        x = (firework_window.winfo_screenwidth() // 2) - (width // 2)
        y = (firework_window.winfo_screenheight() // 2) - (height // 2)
        firework_window.geometry(f'{width}x{height}+{x}+{y}')

        # 烟花文字
        firework_label = tk.Label(firework_window, text="🎆 🎇 ✨",
                                  font=("Arial", 48),
                                  bg="black", fg="white")
        firework_label.pack(expand=True)

        # 2秒后关闭
        firework_window.after(2000, firework_window.destroy)


def main():
    """主函数"""
    root = tk.Tk()
    game = LunarHorseGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()