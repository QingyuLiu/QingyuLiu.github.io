"""Content shared by the English and Chinese editions of the homepage."""

LINKS = {
    "scholar": "https://scholar.google.com/citations?user=5ZRRD5EAAAAJ",
    "github": "https://github.com/QingyuLiu",
    "email": "liuqingyu@pjlab.org.cn",
    "lab": "https://www.shlab.org.cn/",
    "project": "https://ai45lab.github.io/AgentDoG/v2/",
    "report": "https://arxiv.org/abs/2611.41434",
    "repository": "https://github.com/AI45Lab/AgentDoG",
    "models": "https://huggingface.co/collections/AI45Research/agentdog2",
}

COPY = {
    "en": {
        "language": "en", "other_lang": "zh-CN", "other_label": "中文", "other_file": "zh.html",
        "page_title": "Qingyu Liu | AI Agent Safety",
        "description": "Qingyu Liu is a researcher at Shanghai AI Laboratory working on AI agent safety, diagnostic guardrails, and safe recursive self-improvement.",
        "skip": "Skip to content", "nav_label": "Main navigation", "menu": "Menu",
        "nav_about": "About", "nav_research": "Research", "nav_papers": "Publications",
        "nav_background": "Background", "nav_interns": "Internships",
        "role": "Researcher", "lab_name": "Shanghai AI Laboratory",
        "main_name": "Qingyu Liu", "second_name": "刘青羽", "second_lang": "zh-CN",
        "bio": "I study the safety of AI agents that use tools. In {agentdog}, we ask how to catch an unsafe action before an agent takes it. I also study when agents hide failures and what their tool calls reveal about users.",
        "phd_line": "I completed my Ph.D. in Cyberspace Security at Zhejiang University in June 2026 and joined Shanghai AI Laboratory in July.",
        "portrait_alt": "Portrait of Qingyu Liu", "email_label": "Email",
        "recruit_short": "Open to research interns", "recruit_link": "See research topics",
        "research_title": "The AgentDoG series", "series_repo": "Series repository",
        "latest": "Latest work", "release": "Nov 30, 2026",
        "feature_subtitle": "An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks",
        "feature_text": "I co-led AgentDoG2 with Tianyi Zhou. We built guardrails that review an agent’s full trajectory or check its next action before it runs. ATBench-Pro tests whether those guardrails can identify risks that emerge over many steps.",
        "project_label": "Project page", "report_label": "Paper", "model_label": "Models",
        "art_alt": "AgentDoG’s corgi in a lab coat, on the project shield",
        "papers_title": "Selected publications", "all_papers": "Full list on Scholar",
        "filter_label": "Filter publications by research area", "all": "All", "agents": "Agent safety",
        "forensics": "Image forensics", "federated": "Federated learning",
        "equal_note": "* Equal contribution.", "code": "Code",
        "background_title": "Background", "experience": "Research experience", "education": "Education",
        "intern_title": "Research internships",
        "intern_text": "I welcome students interested in agent safety to join me at Shanghai AI Laboratory. I’m particularly interested in AI red teaming, blue-team defenses for agents, and safe recursive self-improvement (RSI).",
        "intern_invite": "If one of these questions interests you, email me and tell me what you’d like to work on.",
        "updated": "Updated December 2026", "top": "Back to top",
    },
    "zh": {
        "language": "zh-CN", "other_lang": "en", "other_label": "EN", "other_file": "index.html",
        "page_title": "刘青羽 Qingyu Liu | 智能体安全",
        "description": "刘青羽，上海人工智能实验室研究员，研究智能体安全、可诊断安全护栏与安全递归自我改进。",
        "skip": "跳到正文", "nav_label": "主导航", "menu": "菜单",
        "nav_about": "关于我", "nav_research": "研究项目", "nav_papers": "代表论文",
        "nav_background": "个人经历", "nav_interns": "研究实习",
        "role": "研究员", "lab_name": "上海人工智能实验室",
        "main_name": "刘青羽", "second_name": "Qingyu Liu", "second_lang": "en",
        "bio": "我研究智能体安全。在最近的 {agentdog} 项目中，我们研究如何在智能体行动前识别风险。我也关心智能体在什么情况下会隐瞒失败，以及工具调用记录会泄露哪些用户隐私。",
        "phd_line": "我于 2026 年 6 月博士毕业于浙江大学网络空间安全专业，同年 7 月加入上海人工智能实验室。",
        "portrait_alt": "刘青羽的照片", "email_label": "邮箱",
        "recruit_short": "欢迎研究实习生加入", "recruit_link": "查看实习方向",
        "research_title": "AgentDoG 系列", "series_repo": "系列代码仓库",
        "latest": "最新工作", "release": "2026 年 11 月 30 日",
        "feature_subtitle": "面向长程智能体任务中新兴风险的高效对齐框架",
        "feature_text": "我与周天奕共同牵头这项工作。我们开发的安全护栏既能回看智能体的完整执行轨迹，也能在下一步动作执行前检查风险。配套基准 ATBench-Pro 用于检验护栏能否识别在多步交互中逐渐显现的风险。",
        "project_label": "项目主页", "report_label": "论文", "model_label": "模型",
        "art_alt": "AgentDoG 项目标志，一只身穿白大褂的柯基犬站在盾牌中",
        "papers_title": "代表论文", "all_papers": "Google Scholar 完整列表",
        "filter_label": "按研究领域筛选论文", "all": "全部", "agents": "智能体安全",
        "forensics": "图像取证", "federated": "联邦学习",
        "equal_note": "* 表示共同第一作者。", "code": "代码",
        "background_title": "个人经历", "experience": "研究经历", "education": "教育背景",
        "intern_title": "研究实习",
        "intern_text": "欢迎对智能体安全感兴趣的同学来上海人工智能实验室实习，一起做 AI 红队测试、智能体蓝队防御，以及安全递归自我改进（Safe RSI）方面的研究。",
        "intern_invite": "如果你对其中某个方向感兴趣，欢迎来信聊聊你最想研究的问题。",
        "updated": "更新于 2026 年 12 月", "top": "回到顶部",
    },
}

SERIES = [
    {
        "name": "AgentDoG 1.5", "date": "2026-05-28", "en_date": "May 2026", "zh_date": "2026 年 5 月",
        "en": "A lightweight guardrail that monitors agents during execution and gives feedback for safety training.",
        "zh": "用轻量级护栏实时监测智能体的执行过程，并为安全对齐训练提供反馈。",
        "project": "https://ai45lab.github.io/AgentDoG/v1_5/", "paper": "https://arxiv.org/abs/2605.29801",
    },
    {
        "name": "AgentDoG", "date": "2026-01-26", "en_date": "Jan 2026", "zh_date": "2026 年 1 月",
        "en": "The original diagnostic guardrail traces an unsafe action to its source, identifies what went wrong, and describes the potential harm.",
        "zh": "初代诊断型护栏从智能体的执行轨迹中追溯风险来源，识别失效方式，并说明可能造成的后果。",
        "project": "https://ai45lab.github.io/AgentDoG/v1/", "paper": "https://arxiv.org/abs/2601.18491",
    },
]

# Authors are shown in publication order. An asterisk marks equal contribution.
PAPERS = [
    {
        "title": "How Much Can Tool Calls Reveal About You? Privacy Leakage from Tool-Call Traces",
        "venue": "arXiv", "year": 2026, "area": "agents",
        "authors": ["Donghang Duan*", "Qingyu Liu*", "Yifei Liu"],
        "paper": "https://arxiv.org/abs/2610.41885", "code": "https://github.com/AI45Lab/PrivacyTrace",
    },
    {
        "title": "Before Agent Tells The Lie: Has Deception Already Been Represented?",
        "venue": "arXiv", "year": 2026, "area": "agents",
        "authors": ["Xinling Li*", "Dadi Guo*", "Qingyu Liu*"],
        "paper": "https://arxiv.org/abs/2610.06576",
    },
    {
        "title": "Are Your Agents Upward Deceivers?", "venue": "ICML", "year": 2026, "area": "agents",
        "authors": ["Dadi Guo*", "Qingyu Liu*", "Dongrui Liu"],
        "paper": "https://proceedings.mlr.press/v306/guo26k.html",
        "code": "https://github.com/QingyuLiu/Agentic-Upward-Deception",
    },
    {
        "title": "R²BD: A Reconstruction-Based Method for Generalizable and Efficient Detection of Fake Images",
        "venue": "IEEE TDSC", "year": 2026, "area": "forensics",
        "authors": ["Qingyu Liu", "Zhongjie Ba", "Jianmin Guo"],
        "paper": "https://doi.org/10.1109/TDSC.2026.3692527", "code": "https://github.com/QingyuLiu/RRBD",
    },
    {
        "title": "Attack-Resistant Watermarking for AIGC Image Forensics via Diffusion-based Semantic Deflection",
        "venue": "ICLR", "year": 2026, "area": "forensics",
        "authors": ["Qingyu Liu", "Yitao Zhang", "Zhongjie Ba"],
        "paper": "https://proceedings.iclr.cc/paper_files/paper/2026/hash/51e2aaa731e8a5edfbda95fd8bd8948b-Abstract-Conference.html",
        "code": "https://github.com/QingyuLiu/PAI",
    },
    {
        "title": "FLTracer: Accurate Poisoning Attack Provenance in Federated Learning",
        "venue": "IEEE TIFS", "year": 2024, "area": "federated",
        "authors": ["Xinyu Zhang*", "Qingyu Liu*", "Zhongjie Ba"],
        "paper": "https://doi.org/10.1109/TIFS.2024.3410014", "code": "https://github.com/Eyr3/FLTracer",
    },
    {
        "title": "Exposing the Deception: Uncovering More Forgery Clues for Deepfake Detection",
        "venue": "AAAI", "year": 2024, "area": "forensics",
        "authors": ["Zhongjie Ba", "Qingyu Liu", "Zhenguang Liu"],
        "paper": "https://doi.org/10.1609/aaai.v38i2.27829",
    },
]

BACKGROUND = {
    "en": {
        "experience": [
            ("Jul 2026 – present", "Shanghai AI Laboratory", "Researcher in AI agent safety. I began working with the AgentDoG team as a research intern in October 2025."),
            ("Jul 2024 – Jan 2025", "Huawei 2012 Laboratories", "Research internship on synthetic image detection and multimodal models for deepfake forensics."),
        ],
        "education": [
            ("Sep 2020 – Jun 2026", "Zhejiang University", "Ph.D. in Cyberspace Security. Advised by Kui Ren and Zhongjie Ba."),
            ("Sep 2016 – Jun 2020", "Beijing Jiaotong University", "B.Eng. in Software Engineering, with a second degree in Accounting."),
        ],
    },
    "zh": {
        "experience": [
            ("2026.07 至今", "上海人工智能实验室", "研究员，研究方向为智能体安全。此前于 2025 年 10 月开始在 AgentDoG 团队实习。"),
            ("2024.07 – 2025.01", "华为 2012 实验室", "研究实习，研究 AI 生成图像检测与多模态模型在深度伪造取证中的应用。"),
        ],
        "education": [
            ("2020.09 – 2026.06", "浙江大学", "网络空间安全博士，师从任奎、巴钟杰。"),
            ("2016.09 – 2020.06", "北京交通大学", "软件工程专业，获工学学士学位与会计双学位。"),
        ],
    },
}
