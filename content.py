"""Biography, projects, and research experience displayed on the homepage."""

LINKS = {
    "scholar": "https://scholar.google.com/citations?user=5ZRRD5EAAAAJ&hl=en",
    "github": "https://github.com/QingyuLiu",
    "email": "liuqingyu@pjlab.org.cn",
    "repository": "https://github.com/AI45Lab/AgentDoG",
}

SERIES = [
    {
        "name": "AgentDoG2", "id": "agentdog2", "date": "2026-11-30", "label": "Nov 2026",
        "description": "Guardrails for long-horizon tasks that assess a full trajectory or check the next action before execution. I co-led this work with Tianyi Zhou.",
        "project": "https://ai45lab.github.io/AgentDoG/v2/", "paper": "https://arxiv.org/abs/2611.41434",
        "title": "AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks",
        "models": "https://huggingface.co/collections/AI45Research/agentdog2",
    },
    {
        "name": "AgentDoG 1.5", "id": "agentdog15", "date": "2026-05-28", "label": "May 2026",
        "description": "Lightweight guardrails that monitor agents as they work and provide feedback for safety alignment.",
        "project": "https://ai45lab.github.io/AgentDoG/v1_5/", "paper": "https://arxiv.org/abs/2605.29801",
        "title": "AgentDoG 1.5: A Lightweight and Scalable Alignment Framework for AI Agent Safety and Security",
    },
    {
        "name": "AgentDoG", "id": "agentdog", "date": "2026-01-26", "label": "Jan 2026",
        "description": "A diagnostic guardrail that identifies where a risk came from, how the agent failed, and what harm could follow.",
        "project": "https://ai45lab.github.io/AgentDoG/v1/", "paper": "https://arxiv.org/abs/2601.18491",
        "title": "AgentDoG: A Diagnostic Guardrail Framework for AI Agent Safety and Security",
    },
]

BACKGROUND = {
    "Research experience": [
        ("Jul 2026 – present", "Shanghai AI Laboratory", "Researcher in the team led by Dongrui Liu and Xia Hu. I began working with the AgentDoG team as a research intern in October 2025."),
        ("Jul 2024 – Jan 2025", "Huawei 2012 Laboratories", "Research internship on synthetic image detection and multimodal models for deepfake forensics."),
    ],
    "Education": [
        ("Sep 2020 – Jun 2026", "Zhejiang University", "Ph.D. in Computer Science and Technology, advised by Zhongjie Ba and Kui Ren."),
        ("Sep 2016 – Jun 2020", "Beijing Jiaotong University", "B.Eng. in Software Engineering, with a second degree in Accounting."),
    ],
}
