# 批量更新角色頁面為守岸人面板樣式的腳本

import os
import re

# 守岸人樣式的CSS模板
SHOREKEEPER_STYLE = '''    <style>
        .official-page {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding-top: 90px;
            position: relative;
            overflow: hidden;
        }

        .char-main-container {
            width: 90%;
            max-width: 1400px;
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 2rem;
            align-items: center;
            z-index: 5;
        }

        .char-visual {
            position: relative;
            height: 80vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .char-visual img {
            max-height: 100%;
            width: auto;
            filter: drop-shadow(0 0 30px rgba(135, 206, 235, 0.4));
            animation: floatChar 6s ease-in-out infinite;
        }

        @keyframes floatChar {

            0%,
            100% {
                transform: translateY(0);
            }

            50% {
                transform: translateY(-20px);
            }
        }

        .char-info-panel {
            background: rgba(15, 23, 42, 0.7);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 4px;
            padding: 3rem;
            position: relative;
            clip-path: polygon(0 0, 100% 0, 100% calc(100% - 40px), calc(100% - 40px) 100%, 0 100%);
        }

        .vertical-name {
            position: absolute;
            top: -20px;
            left: -40px;
            writing-mode: vertical-rl;
            text-orientation: mixed;
            font-size: 5rem;
            font-weight: 900;
            color: rgba(255, 255, 255, 0.05);
            pointer-events: none;
            text-transform: uppercase;
        }

        .char-header {
            margin-bottom: 2rem;
            border-left: 4px solid var(--accent-color);
            padding-left: 1.5rem;
        }

        .char-header h1 {
            font-size: 3.5rem;
            letter-spacing: 5px;
            margin-bottom: 0.5rem;
        }

        .char-header .english-name {
            font-size: 1.2rem;
            color: var(--accent-color);
            letter-spacing: 4px;
            text-transform: uppercase;
        }

        .attr-badge {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            background: rgba(255, 255, 255, 0.1);
            padding: 0.5rem 1.5rem;
            border-radius: 20px;
            margin-bottom: 2rem;
            font-weight: 600;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }

        .attr-badge i {
            color: var(--accent-color);
        }

        /* Tabs System */
        .tabs {
            margin-bottom: 2rem;
        }

        .tab-nav {
            display: flex;
            gap: 2rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 2rem;
        }

        .tab-btn {
            background: none;
            border: none;
            color: #94a3b8;
            padding: 1rem 0;
            cursor: pointer;
            font-weight: 600;
            font-size: 1rem;
            transition: all 0.3s;
            position: relative;
        }

        .tab-btn.active {
            color: white;
        }

        .tab-btn.active::after {
            content: '';
            position: absolute;
            bottom: -1px;
            left: 0;
            width: 100%;
            height: 2px;
            background: var(--accent-color);
        }

        .tab-content {
            display: none;
            animation: fadeIn 0.5s ease;
        }

        .tab-content.active {
            display: block;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }

            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .basic-info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
        }

        .info-box {
            background: rgba(255, 255, 255, 0.03);
            padding: 1rem;
            border-left: 2px solid rgba(255, 255, 255, 0.1);
        }

        .info-label {
            font-size: 0.75rem;
            color: #64748b;
            text-transform: uppercase;
            margin-bottom: 5px;
        }

        .skill-item {
            display: flex;
            gap: 1.5rem;
            margin-bottom: 1.5rem;
            align-items: flex-start;
        }

        .skill-icon-circle {
            width: 45px;
            height: 45px;
            background: var(--accent-color);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            box-shadow: 0 0 15px var(--accent-color);
        }

        .skill-text h4 {
            font-size: 1.1rem;
            margin-bottom: 5px;
            color: white;
        }

        .skill-text p {
            font-size: 0.9rem;
            color: #94a3b8;
            line-height: 1.5;
        }

        .lore-text {
            line-height: 1.8;
            color: #cbd5e1;
            font-size: 1rem;
        }

        .close-btn {
            margin-top: 2rem;
            display: inline-block;
            padding: 0.8rem 2.5rem;
            border: 1px solid var(--accent-color);
            color: var(--accent-color);
            font-weight: 700;
            letter-spacing: 2px;
            transition: all 0.3s;
        }

        .close-btn:hover {
            background: var(--accent-color);
            color: white;
            box-shadow: 0 0 20px var(--accent-color);
        }

        @media (max-width: 1024px) {
            .char-main-container {
                grid-template-columns: 1fr;
                padding-top: 2rem;
            }

            .char-visual {
                height: 50vh;
            }

            .char-info-panel {
                padding: 2rem;
            }
        }
    </style>'''

# 守岸人樣式的導航欄
SHOREKEEPER_NAV = '''    <div class="video-background">
        <video autoplay muted loop playsinline id="bg-video">
            <source src="VIDEO_SOURCE" type="video/mp4">
        </video>
        <div class="video-overlay"></div>
    </div>

    <!-- Navigation -->
    <nav class="navbar">
        <div class="logo">Wuthering Waves</div>
        <ul class="nav-links">
            <li><a href="index.html#home">首頁</a></li>
            <li><a href="index.html#about">關於</a></li>
            <li><a href="characters.html">角色</a></li>
            <li><a href="index.html#contact">資訊</a></li>
        </ul>
        <div class="hamburger">
            <i class="fas fa-bars"></i>
        </div>
    </nav>'''

def update_character_file(filepath):
    """更新單個角色檔案為守岸人樣式"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 替換style標籤內容
    content = re.sub(r'<style>.*?</style>', SHOREKEEPER_STYLE, content, flags=re.DOTALL)
    
    # 替換導航欄結構（從<body>到<main>之間）
    # 先提取視頻源
    video_match = re.search(r'<source src="([^"]+)"', content)
    video_src = video_match.group(1) if video_match else "https://wutheringwaves.kurogames.com/static4.0/assets/1.0-bg-f77d7100.mp4"
    
    nav_html = SHOREKEEPER_NAV.replace('VIDEO_SOURCE', video_src)
    
    # 替換從<body>到<main>之間的內容
    content = re.sub(
        r'<body>.*?<main',
        f'<body>\n{nav_html}\n\n    <main',
        content,
        flags=re.DOTALL
    )
    
    # 更新footer
    content = re.sub(
        r'<footer>.*?</footer>',
        '''    <!-- Footer -->
    <footer>
        <p>&copy; 2025 鳴潮角色介紹 Fan Page. Built with ❤️.</p>
    </footer>''',
        content,
        flags=re.DOTALL
    )
    
    # 確保有音頻元素和腳本
    if '<audio id="click-music"' not in content:
        content = content.replace(
            '</footer>',
            '''</footer>

    <audio id="click-music" src="https://wutheringwaves.kurogames.com/static4.0/assets/click-6f57957c.mp3"></audio>
    <script src="script.js"></script>'''
        )
    
    # 寫回檔案
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ 已更新: {os.path.basename(filepath)}")

# 需要更新的角色檔案列表（排除已更新的）
characters_to_update = [
    'jiyan.html', 'changli.html', 'yinlin.html', 'zhezhi.html',
    'camellya.html', 'chisaki.html', 'cantarella.html', 'chouyuan.html',
    'calcharo.html', 'chixia.html', 'jianxin.html', 'lingyang.html',
    'sanhua.html', 'verina.html', 'yangyang.html'
]

# 執行更新
base_dir = r'c:\Users\Joyce\OneDrive\Desktop\website'
for char_file in characters_to_update:
    filepath = os.path.join(base_dir, char_file)
    if os.path.exists(filepath):
        try:
            update_character_file(filepath)
        except Exception as e:
            print(f"✗ 更新失敗 {char_file}: {e}")
    else:
        print(f"✗ 檔案不存在: {char_file}")

print("\n所有角色頁面更新完成！")
