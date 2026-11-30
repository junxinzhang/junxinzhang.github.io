#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dedicated Bare-Metal Mac Rental & Rent-to-Own page generator (mac-rental.html).
- Mac mini (M6 / M4 Pro / M5 Pro): Quarterly or Annual (12-month Rent-to-Own) ONLY.
- Mac Studio (M5 Ultra 96GB+4TB / 512GB+8TB): Monthly rental OR Annual (12-month Rent-to-Own).
- 100% Airwallex Billing checkout (NO Stripe).
"""
import html
import json


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def fmt_num(n) -> str:
    return f"{int(round(float(n))):,}"


COPY = {
    "zh": {
        "title": "海外独享 Mac 裸机租购（Mac mini / Mac Studio）· 满 12 个月送真机 | Zaokit",
        "desc": "独享物理 Mac mini（M6 / M4 Pro / M5 Pro）与 Mac Studio M5 Ultra（96GB+4TB / 512GB+8TB）海外 9 国原生宽带托管。Mac mini 年付 12 个月送真机，Mac Studio 支持灵活月付，统一 Airwallex 全球收款。",
        "nav_label": "裸机租购",
        "back_home": "← 返回 ClaudeOps 全托管",
        "eyebrow": "Airwallex 全球直付 · 9 国原生宽带物理整机 · 零虚拟化",
        "h1": "海外独享物理 Mac 裸机租购",
        "lead": "专为本地开源大模型（Ollama / DeepSeek / MLX）、iOS CI/CD 构建与海外原生环境打造。Mac mini 年付 12 个月机器产权归您所有；Mac Studio 旗舰算力支持灵活月付，累计满 3 年机器归您所有。",
        "banner_title": "核心政策：Mac mini 年付 12 月送真机 · Mac Studio 累计满 3 年送真机",
        "banner_sub": "同价云厂商（如 MacStadium / Scaleway）租完收回；Zaokit 年付满 12 个月硬件归属权直接转移给您（邮寄回国邮费与清关自理，或满期后仅需 $49/月继续机房托管）。",
        "mini_tag": "MAC MINI · 仅支持季度付或年付",
        "mini_h2": "Mac mini 物理整机（不支持月付）",
        "mini_sub": "全部为全新物理整机独享 + 完整 Root 权限。选择「年付 12 个月」满期真机归您；短期项目可选「季度付（每 3 个月）」。",
        "tab_yr": "年付 12 个月 · 满期送真机",
        "tab_yr_pill": "机器归你",
        "tab_qtr": "季度付 · 每 3 个月",
        "tab_qtr_pill": "纯租用",
        "studio_tag": "MAC STUDIO · 唯一支持月付的裸机",
        "studio_h2": "Mac Studio M5 Ultra 旗舰算力",
        "studio_sub": "超高统一内存带宽，本地流畅运行 70B–671B 开源大模型与多 Agent 推理集群。唯一支持灵活按月付的裸机，月付或年付累计满 36 个月（3 年）机器归属权归您所有。",
        "tab_studio_yr": "年付优惠 · 满 3 年送真机",
        "tab_studio_yr_pill": "更省钱",
        "billed_studio_yr": "年付 {sym}{total} / 年 · 累计满 3 年机器归您",
        "billed_studio_mo": "按月续费 {sym}{total} / 月 · 累计满 36 个月机器归您",
        "tab_mo": "按月付 · 唯一支持月付",
        "tab_mo_pill": "灵活纯租",
        "per_mo": "/月",
        "billed_yr": "年付一次结清 {sym}{total} · 满 12 月机器归您",
        "billed_qtr": "季度付 {sym}{total} / 3 个月（纯租用，不含送机）",
        "billed_mo": "按月自动续费 {sym}{total} / 月（纯租用，不含送机）",
        "btn_airwallex": "Airwallex 立即开通",
        "btn_contact": "对公转账 / 大额咨询",
        "own_badge": "年付满 12 月归属权归您",
        "qtr_badge": "每 3 个月结算 · 随时可退",
        "mo_badge": "支持按月灵活租用",
        "mini_cards": [
            {
                "sku": "mac_m6_16_256",
                "badge": "入门爆款 · 年付送真机",
                "name": "Mac mini · M6 芯片（入门）",
                "spec": "16GB 统一内存 · 256GB SSD",
                "fit": "适合轻量独立开发、跨境原生住宅环境与 24h 自动化常驻脚本",
                "features": [
                    "Apple M6 芯片 · 16GB 统一内存 · 256GB NVMe SSD",
                    "物理整机独享 + 完整 macOS Root 管理员权限",
                    "9 国原生本地宽带节点任选（澳/美/新/日/加等）",
                    "年付 12 个月满期机器归您（邮寄回国邮费自理）",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m6_16_512",
                "badge": "引流爆款 · 年付送真机",
                "name": "Mac mini · M6 芯片",
                "spec": "16GB 统一内存 · 512GB SSD",
                "fit": "适合独立开发、跨境原生环境、24h 自动化脚本与轻量 AI 工作流",
                "features": [
                    "Apple M6 芯片 · 16GB 统一内存 · 512GB NVMe SSD",
                    "物理整机独享 + 完整 macOS Root 管理员权限",
                    "9 国原生本地宽带节点任选（澳/美/新/日/加等）",
                    "年付 12 个月满期机器归您（邮寄回国邮费自理）",
                ],
                "featured": True,
            },
            {
                "sku": "mac_m4p_48_1t",
                "badge": "高性价比大内存",
                "name": "Mac mini · M4 Pro 芯片",
                "spec": "48GB 统一内存 · 1TB SSD",
                "fit": "适合 Xcode / Docker 重度编译、32B 本地模型推理与多开容器",
                "features": [
                    "Apple M4 Pro 芯片 · 48GB 统一内存 · 1TB NVMe SSD",
                    "高内存带宽，轻松承载多容器与本地 32B 量化模型",
                    "Thunderbolt 5 架构 + 物理整机独享 + Root 权限",
                    "年付 12 个月满期机器归您（或满期后 $49/月续托管）",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5p_24_512",
                "badge": "新一代 Pro 芯片",
                "name": "Mac mini · M5 Pro 芯片",
                "spec": "24GB 统一内存 · 512GB SSD",
                "fit": "适合追求最新一代单核/GPU 性能的 iOS CI/CD 与高频开发",
                "features": [
                    "Apple M5 Pro 芯片 · 24GB 统一内存 · 512GB NVMe SSD",
                    "新一代神经网络引擎，编译与本地推理提速显著",
                    "物理整机独享 + RustDesk / SSH / 屏幕共享全开",
                    "年付 12 个月满期机器归您（邮寄回国邮费自理）",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5p_48_1t",
                "badge": "主力开发推荐",
                "name": "Mac mini · M5 Pro 芯片",
                "spec": "48GB 统一内存 · 1TB SSD",
                "fit": "适合全栈重度研发、多 Agent 本地并发与 48GB 级私有模型部署",
                "features": [
                    "Apple M5 Pro 芯片 · 48GB 统一内存 · 1TB NVMe SSD",
                    "大内存 + 新架构双重加持，兼顾开发与本地 AI 算力",
                    "9 国原生宽带物理机房 + Apple 原厂硬件质保",
                    "年付 12 个月满期机器归您（或满期后 $49/月续托管）",
                ],
                "featured": False,
            },
        ],
        "studio_cards": [
            {
                "sku": "mac_m5u_96_4t",
                "badge": "支持月付 · 旗舰算力主力",
                "name": "Mac Studio · M5 Ultra",
                "spec": "96GB 统一内存 · 4TB SSD",
                "fit": "面向 70B–120B 本地开源大模型、多 Agent 推理集群与 4K/8K 渲染",
                "features": [
                    "Apple M5 Ultra 旗舰芯片 · 96GB 超高带宽统一内存",
                    "4TB 超高速原生 SSD，轻松存放多套本地权重与数据集",
                    "唯一支持按月灵活租用的物理裸机，累计满 36 个月（3 年）归属权归您",
                    "10Gb 以太网 + 9 国原生机房托管 + 硬件故障极速响应",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5u_512_8t",
                "badge": "满血顶配 · 私有大模型怪兽",
                "name": "Mac Studio · M5 Ultra 顶配",
                "spec": "512GB 统一内存 · 8TB SSD",
                "fit": "单机直跑满血 DeepSeek-R1 / 671B 超大参数私有模型，企业级 AI 研发首选",
                "features": [
                    "Apple M5 Ultra 满血版 · 512GB 巨量统一内存",
                    "8TB 旗舰级 SSD 存储，告别多卡互联通信瓶颈",
                    "支持按月或按年订阅，累计满 36 个月（3 年）满期产权转移（支持对公发票）",
                    "独立机位供电 + 专属网络带宽 + 硬件级完全物理隔离",
                ],
                "featured": True,
            },
        ],
        "rules_tag": "透明交付边界",
        "rules_h2": "裸机租购 vs ClaudeOps 全托管：清晰边界，按需选择",
        "inc_title": "裸机租购包含（纯 IaaS 物理硬件）",
        "inc_items": [
            "100% 物理整机独享，完整 macOS 管理员 Root 权限，零虚拟化损耗",
            "9 国本地原生宽带机房可选，SSH / Apple 屏幕共享 / RustDesk 全开",
            "年付 12 个月满期后机器归属权归您（支持顺丰/DHL 邮寄回国，邮费与清关自理；或满期后仅收 $49/月继续托管）",
            "托管期间硬件享 Apple 官方质保、远程电源重启与断网排查",
        ],
        "exc_title": "不包含以下全托管增值项（按需另选 ClaudeOps）",
        "exc_items": [
            "不含 Claude / AI 官方订阅账号与防封兜底（需自行管理海外账号）",
            "不含 ClaudeOps 企业级 BGP 跨境专线（仅含机房原生宽带）",
            "不含 7×16h / 7×24h AI 工程顾问与工具链代调优服务",
            "不含 6TB–30TB 赠送云存储空间",
        ],
        "upsell_html": '如果您希望开箱即用、<strong>包含 Claude 官方订阅 + 防封兜底 + 企业专线 + 7×24h 运维</strong>，请直接选择 <a href="./#pricing">ClaudeOps 个人 / 企业全托管方案 →</a>',
        "trust": "所有裸机租购均由 Airwallex 空中云汇全球收单通道处理，支持 7 种主流币种与企业卡直付，零隐藏费用。",
        "toast_ok": "Airwallex 支付成功！我们将在当天为您分配物理机器并发送连接凭证至您的邮箱。",
        "loading": "正在跳转 Airwallex 收银台...",
        "home_callout_tag": "纯硬件算力",
        "home_callout_title": "不需要 Claude 订阅，只要海外独享物理 Mac 裸机 / 本地大模型算力？",
        "home_callout_desc": "Mac mini（M6 / M4 Pro / M5 Pro）$209/月起，年付满 12 月送真机；Mac Studio M5 Ultra（96G+4T / 512G+8T）支持灵活月付，累计满 3 年送真机。",
        "home_callout_cta": "查看裸机租购方案 →",
    },
    "zh-tw": {
        "title": "海外獨享 Mac 裸機租購（Mac mini / Mac Studio）· 滿 12 個月送真機 | Zaokit",
        "desc": "獨享實體 Mac mini（M6 / M4 Pro / M5 Pro）與 Mac Studio M5 Ultra（96GB+4TB / 512GB+8TB）海外 9 國原生寬頻託管。Mac mini 年付 12 個月送真機，Mac Studio 支援彈性月付，統一 Airwallex 全球收款。",
        "nav_label": "裸機租購",
        "back_home": "← 返回 ClaudeOps 全託管",
        "eyebrow": "Airwallex 全球直付 · 9 國原生寬頻實體整機 · 零虛擬化",
        "h1": "海外獨享實體 Mac 裸機租購",
        "lead": "專為本地開源大模型（Ollama / DeepSeek / MLX）、iOS CI/CD 建置與海外原生環境打造。Mac mini 年付 12 個月機器產權歸您所有；Mac Studio 旗艦算力支援彈性月付，累計滿 3 年機器歸您所有。",
        "banner_title": "核心政策：Mac mini 年付 12 月送真機 · Mac Studio 累計滿 3 年送真機",
        "banner_sub": "同價雲端廠商租完收回；Zaokit 年付滿 12 個月硬體歸屬權直接移轉給您（跨國郵寄運費與關稅自理，或滿期後僅需 $49/月繼續機房託管）。",
        "mini_tag": "MAC MINI · 僅支援季付或年付",
        "mini_h2": "Mac mini 實體整機（不支援月付）",
        "mini_sub": "全部為全新實體整機獨享 + 完整 Root 權限。選擇「年付 12 個月」滿期真機歸您；短期專案可選「季付（每 3 個月）」。",
        "tab_yr": "年付 12 個月 · 滿期送真機",
        "tab_yr_pill": "機器歸你",
        "tab_qtr": "季付 · 每 3 個月",
        "tab_qtr_pill": "純租用",
        "studio_tag": "MAC STUDIO · 唯一支援月付的裸機",
        "studio_h2": "Mac Studio M5 Ultra 旗艦算力",
        "studio_sub": "超高統一記憶體頻寬，本地流暢運行 70B–671B 開源大模型與多 Agent 推理叢集。唯一支援彈性按月付的裸機，月付或年付累計滿 36 個月（3 年）機器歸屬權歸您所有。",
        "tab_studio_yr": "年付優惠 · 滿 3 年送真機",
        "tab_studio_yr_pill": "更省錢",
        "billed_studio_yr": "年付 {sym}{total} / 年 · 累計滿 3 年機器歸您",
        "billed_studio_mo": "按月續費 {sym}{total} / 月 · 累計滿 36 個月機器歸您",
        "tab_mo": "按月付 · 唯一支援月付",
        "tab_mo_pill": "彈性純租",
        "per_mo": "/月",
        "billed_yr": "年付一次結清 {sym}{total} · 滿 12 月機器歸您",
        "billed_qtr": "季付 {sym}{total} / 3 個月（純租用，不含送機）",
        "billed_mo": "按月自動續費 {sym}{total} / 月（純租用，不含送機）",
        "btn_airwallex": "Airwallex 立即開通",
        "btn_contact": "對公轉帳 / 大額諮詢",
        "own_badge": "年付滿 12 月歸屬權歸您",
        "qtr_badge": "每 3 個月結算 · 隨時可退",
        "mo_badge": "支援按月彈性租用",
        "mini_cards": [
            {
                "sku": "mac_m6_16_256",
                "badge": "入門爆款 · 年付送真機",
                "name": "Mac mini · M6 晶片（入門）",
                "spec": "16GB 統一記憶體 · 256GB SSD",
                "fit": "適合輕量獨立開發、跨境原生住宅環境與 24h 自動化常駐腳本",
                "features": [
                    "Apple M6 晶片 · 16GB 統一記憶體 · 256GB NVMe SSD",
                    "實體整機獨享 + 完整 macOS Root 管理員權限",
                    "9 國原生本地寬頻節點任選（澳/美/新/日/加等）",
                    "年付 12 個月滿期機器歸您（跨國運費自理）",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m6_16_512",
                "badge": "人氣爆款 · 年付送真機",
                "name": "Mac mini · M6 晶片",
                "spec": "16GB 統一記憶體 · 512GB SSD",
                "fit": "適合獨立開發、跨境原生環境、24h 自動化腳本與輕量 AI 工作流",
                "features": [
                    "Apple M6 晶片 · 16GB 統一記憶體 · 512GB NVMe SSD",
                    "實體整機獨享 + 完整 macOS Root 管理員權限",
                    "9 國原生本地寬頻節點任選（澳/美/新/日/加等）",
                    "年付 12 個月滿期機器歸您（跨國運費自理）",
                ],
                "featured": True,
            },
            {
                "sku": "mac_m4p_48_1t",
                "badge": "高性價比大記憶體",
                "name": "Mac mini · M4 Pro 晶片",
                "spec": "48GB 統一記憶體 · 1TB SSD",
                "fit": "適合 Xcode / Docker 重度編譯、32B 本地模型推理與多開容器",
                "features": [
                    "Apple M4 Pro 晶片 · 48GB 統一記憶體 · 1TB NVMe SSD",
                    "高記憶體頻寬，輕鬆承載多容器與本地 32B 量化模型",
                    "Thunderbolt 5 架構 + 實體整機獨享 + Root 權限",
                    "年付 12 個月滿期機器歸您（或滿期後 $49/月續託管）",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5p_24_512",
                "badge": "新一代 Pro 晶片",
                "name": "Mac mini · M5 Pro 晶片",
                "spec": "24GB 統一記憶體 · 512GB SSD",
                "fit": "適合追求最新一代單核/GPU 效能的 iOS CI/CD 與高頻開發",
                "features": [
                    "Apple M5 Pro 晶片 · 24GB 統一記憶體 · 512GB NVMe SSD",
                    "新一代神經網路引擎，編譯與本地推理顯著提速",
                    "實體整機獨享 + RustDesk / SSH / 螢幕共享全開",
                    "年付 12 個月滿期機器歸您（跨國運費自理）",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5p_48_1t",
                "badge": "主力開發推薦",
                "name": "Mac mini · M5 Pro 晶片",
                "spec": "48GB 統一記憶體 · 1TB SSD",
                "fit": "適合全端重度研發、多 Agent 本地並發與 48GB 級私有模型部署",
                "features": [
                    "Apple M5 Pro 晶片 · 48GB 統一記憶體 · 1TB NVMe SSD",
                    "大記憶體 + 新架構雙重加持，兼顧開發與本地 AI 算力",
                    "9 國原生寬頻實體機房 + Apple 原廠硬體保固",
                    "年付 12 個月滿期機器歸您（或滿期後 $49/月續託管）",
                ],
                "featured": False,
            },
        ],
        "studio_cards": [
            {
                "sku": "mac_m5u_96_4t",
                "badge": "支援月付 · 旗艦算力主力",
                "name": "Mac Studio · M5 Ultra",
                "spec": "96GB 統一記憶體 · 4TB SSD",
                "fit": "面向 70B–120B 本地開源大模型、多 Agent 推理叢集與 4K/8K 渲染",
                "features": [
                    "Apple M5 Ultra 旗艦晶片 · 96GB 超高頻寬統一記憶體",
                    "4TB 超高速原生 SSD，輕鬆存放多套本地權重與資料集",
                    "唯一支援按月彈性租用的實體裸機，累計滿 36 個月（3 年）歸屬權歸您",
                    "10Gb 乙太網 + 9 國原生機房託管 + 硬體故障極速響應",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5u_512_8t",
                "badge": "滿血頂配 · 私有大模型怪獸",
                "name": "Mac Studio · M5 Ultra 頂配",
                "spec": "512GB 統一記憶體 · 8TB SSD",
                "fit": "單機直跑滿血 DeepSeek-R1 / 671B 超大參數私有模型，企業級 AI 研發首選",
                "features": [
                    "Apple M5 Ultra 滿血版 · 512GB 巨量統一記憶體",
                    "8TB 旗艦級 SSD 儲存，告別多卡互聯通訊瓶頸",
                    "支援按月或按年訂閱，累計滿 36 個月（3 年）滿期產權移轉（支援企業發票）",
                    "獨立機位供電 + 專屬網路頻寬 + 硬體級完全實體隔離",
                ],
                "featured": True,
            },
        ],
        "rules_tag": "透明交付邊界",
        "rules_h2": "裸機租購 vs ClaudeOps 全託管：清晰邊界，按需選擇",
        "inc_title": "裸機租購包含（純 IaaS 實體硬體）",
        "inc_items": [
            "100% 實體整機獨享，完整 macOS 管理員 Root 權限，零虛擬化損耗",
            "9 國本地原生寬頻機房可選，SSH / Apple 螢幕共享 / RustDesk 全開",
            "年付 12 個月滿期後機器歸屬權歸您（跨國郵寄運費與關稅自理；或滿期後僅收 $49/月繼續託管）",
            "託管期間硬體享 Apple 官方保固、遠端電源重啟與斷網排查",
        ],
        "exc_title": "不包含以下全託管增值項（按需另選 ClaudeOps）",
        "exc_items": [
            "不含 Claude / AI 官方訂閱帳號與防封兜底（需自行管理海外帳號）",
            "不含 ClaudeOps 企業級 BGP 跨境專線（僅含機房原生寬頻）",
            "不含 7×16h / 7×24h AI 工程顧問與工具鏈代調優服務",
            "不含 6TB–30TB 贈送雲端儲存空間",
        ],
        "upsell_html": '如果您希望開箱即用、<strong>包含 Claude 官方訂閱 + 防封兜底 + 企業專線 + 7×24h 維運</strong>，請直接選擇 <a href="./#pricing">ClaudeOps 個人 / 企業全託管方案 →</a>',
        "trust": "所有裸機租購均由 Airwallex 全球收單通道處理，支援 7 種主流幣種與企業卡直付，零隱藏費用。",
        "toast_ok": "Airwallex 付款成功！我們將在當天為您分配實體機器並發送連線憑證至您的信箱。",
        "loading": "正在跳轉 Airwallex 收銀台...",
        "home_callout_tag": "純硬體算力",
        "home_callout_title": "不需要 Claude 訂閱，只要海外獨享實體 Mac 裸機 / 本地大模型算力？",
        "home_callout_desc": "Mac mini（M6 / M4 Pro / M5 Pro）$209/月起，年付滿 12 月送真機；Mac Studio M5 Ultra（96G+4T / 512G+8T）支援彈性月付，累計滿 3 年送真機。",
        "home_callout_cta": "查看裸機租購方案 →",
    },
    "en": {
        "title": "Dedicated Bare-Metal Mac Rental & Rent-to-Own (Mac mini / Mac Studio) | Zaokit",
        "desc": "Dedicated physical Mac mini (M6 / M4 Pro / M5 Pro) and Mac Studio M5 Ultra (96GB+4TB / 512GB+8TB) hosted on native broadband across 9 countries. 12-month annual plans transfer full hardware ownership. Powered by Airwallex.",
        "nav_label": "Mac Rental",
        "back_home": "← Back to ClaudeOps Managed",
        "eyebrow": "Airwallex Global Billing · 9-Country Native Broadband · 100% Bare-Metal",
        "h1": "Dedicated Bare-Metal Mac Rental & Rent-to-Own",
        "lead": "Built for local open-weights LLMs (Ollama / DeepSeek / MLX), iOS CI/CD builds, and clean overseas native environments. Annual 12-month Mac mini plans transfer hardware ownership to you; Mac Studio M5 Ultra supports monthly billing with full ownership after 3 years.",
        "banner_title": "Rent-to-Own: Mac mini 12-Mo Annual = You Own It · Mac Studio 36-Mo = You Own It",
        "banner_sub": "Cloud rivals (MacStadium / Scaleway) charge the same price and keep the hardware. On Zaokit annual plans, full ownership transfers to you after 12 months (worldwide shipping at buyer's expense, or stay hosted from $49/mo).",
        "mini_tag": "MAC MINI · QUARTERLY OR ANNUAL ONLY",
        "mini_h2": "Dedicated Mac mini (Quarterly / Annual)",
        "mini_sub": "100% dedicated physical Mac mini with full macOS root access. Choose Annual (12 months) to own the hardware at term end, or Quarterly (every 3 months) for shorter projects. Monthly billing is not offered on Mac mini.",
        "tab_yr": "Annual (12 Mo) · Own the Mac",
        "tab_yr_pill": "Rent-to-Own",
        "tab_qtr": "Quarterly (3 Mo)",
        "tab_qtr_pill": "Rental Only",
        "studio_tag": "MAC STUDIO · ONLY TIER WITH MONTHLY BILLING",
        "studio_h2": "Mac Studio M5 Ultra Flagship Compute",
        "studio_sub": "Massive unified memory bandwidth for running 70B–671B local models and multi-agent clusters. The only bare-metal tier with flexible monthly billing — reach 36 months (3 years) cumulative to own the workstation.",
        "tab_studio_yr": "Annual Discount · Own at 36 Mo",
        "tab_studio_yr_pill": "Save More",
        "billed_studio_yr": "Billed {sym}{total} / yr · Hardware is yours after 36 mo (3 yrs)",
        "billed_studio_mo": "Billed {sym}{total} / mo · Hardware is yours after 36 mo (3 yrs)",
        "tab_mo": "Monthly · Flexible Rental",
        "tab_mo_pill": "Monthly Available",
        "per_mo": "/mo",
        "billed_yr": "Billed {sym}{total} upfront / yr · Hardware is yours after 12 mo",
        "billed_qtr": "Billed {sym}{total} every 3 months (rental only)",
        "billed_mo": "Billed {sym}{total} monthly (flexible rental)",
        "btn_airwallex": "Checkout with Airwallex",
        "btn_contact": "Wire / Enterprise Invoice",
        "own_badge": "Full ownership after 12 mo",
        "qtr_badge": "3-month cycle · Cancel anytime",
        "mo_badge": "Flexible month-to-month",
        "mini_cards": [
            {
                "sku": "mac_m6_16_256",
                "badge": "Entry Pick · Rent-to-Own",
                "name": "Mac mini · M6 Chip (Base)",
                "spec": "16GB Unified Memory · 256GB SSD",
                "fit": "Best entry point for lightweight dev, clean native IP environments & 24/7 automation",
                "features": [
                    "Apple M6 chip · 16GB unified memory · 256GB NVMe SSD",
                    "100% dedicated physical machine with full macOS root access",
                    "Choice of 9 native broadband locations (AU/US/SG/JP/CA & more)",
                    "Annual 12-mo plan transfers full hardware ownership (shipping at cost)",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m6_16_512",
                "badge": "Best Value · Rent-to-Own",
                "name": "Mac mini · M6 Chip",
                "spec": "16GB Unified Memory · 512GB SSD",
                "fit": "Ideal for indie developers, overseas native environments, 24/7 automation & light AI workflows",
                "features": [
                    "Apple M6 chip · 16GB unified memory · 512GB NVMe SSD",
                    "100% dedicated physical machine with full macOS root access",
                    "Choice of 9 native broadband locations (AU/US/SG/JP/CA & more)",
                    "Annual 12-mo plan transfers full hardware ownership (shipping at cost)",
                ],
                "featured": True,
            },
            {
                "sku": "mac_m4p_48_1t",
                "badge": "High-RAM Sweet Spot",
                "name": "Mac mini · M4 Pro Chip",
                "spec": "48GB Unified Memory · 1TB SSD",
                "fit": "Built for heavy Xcode/Docker builds, local 32B quantized LLMs & multi-container workloads",
                "features": [
                    "Apple M4 Pro chip · 48GB unified memory · 1TB NVMe SSD",
                    "High memory bandwidth for local 32B models & parallel builds",
                    "Thunderbolt 5 architecture · Dedicated bare-metal + root",
                    "Annual 12-mo plan transfers full ownership (or $49/mo colocation after)",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5p_24_512",
                "badge": "Next-Gen Pro Silicon",
                "name": "Mac mini · M5 Pro Chip",
                "spec": "24GB Unified Memory · 512GB SSD",
                "fit": "Great for fast iOS/macOS CI/CD pipelines needing latest-gen single-core & GPU speed",
                "features": [
                    "Apple M5 Pro chip · 24GB unified memory · 512GB NVMe SSD",
                    "Next-gen Neural Engine for faster builds & local inference",
                    "Dedicated hardware · SSH, Screen Sharing & RustDesk unlocked",
                    "Annual 12-mo plan transfers full hardware ownership (shipping at cost)",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5p_48_1t",
                "badge": "Pro Developer Pick",
                "name": "Mac mini · M5 Pro Chip",
                "spec": "48GB Unified Memory · 1TB SSD",
                "fit": "Designed for full-stack teams, multi-agent local concurrency & 48GB private model hosting",
                "features": [
                    "Apple M5 Pro chip · 48GB unified memory · 1TB NVMe SSD",
                    "48GB unified memory + latest M5 Pro compute architecture",
                    "9-country native broadband + Apple official hardware warranty",
                    "Annual 12-mo plan transfers full ownership (or $49/mo colocation after)",
                ],
                "featured": False,
            },
        ],
        "studio_cards": [
            {
                "sku": "mac_m5u_96_4t",
                "badge": "Monthly Available · AI Workhorse",
                "name": "Mac Studio · M5 Ultra",
                "spec": "96GB Unified Memory · 4TB SSD",
                "fit": "Built for 70B–120B local open-weights LLMs, multi-agent clusters & 4K/8K rendering",
                "features": [
                    "Apple M5 Ultra silicon · 96GB ultra-high-bandwidth unified memory",
                    "4TB ultra-fast internal SSD for multiple model weights & datasets",
                    "Flexible monthly or annual billing — full hardware ownership after 36 months",
                    "10Gb Ethernet · 9-country native hosting · priority hardware support",
                ],
                "featured": False,
            },
            {
                "sku": "mac_m5u_512_8t",
                "badge": "Maxed Out · 671B Local LLM Beast",
                "name": "Mac Studio · M5 Ultra Maxed",
                "spec": "512GB Unified Memory · 8TB SSD",
                "fit": "Run full DeepSeek-R1 / 671B parameter models privately on a single workstation",
                "features": [
                    "Apple M5 Ultra top-bin silicon · 512GB unified memory",
                    "8TB flagship SSD — zero multi-GPU interconnect bottlenecks",
                    "Monthly or annual billing — full hardware ownership after 36 months (corporate invoice ready)",
                    "Dedicated power & rack space · 100% hardware-level isolation",
                ],
                "featured": True,
            },
        ],
        "rules_tag": "CLEAR SCOPE",
        "rules_h2": "Bare-Metal Rental vs. ClaudeOps Managed: Clear Boundaries",
        "inc_title": "Included in Bare-Metal Rental (Pure IaaS Hardware)",
        "inc_items": [
            "100% dedicated physical Mac with full macOS root access — zero virtualization",
            "Native local broadband across 9 countries; SSH, Screen Sharing & RustDesk unlocked",
            "Annual 12-mo plans transfer full hardware ownership (ship worldwide at buyer's cost, or continue colocation from $49/mo)",
            "Apple hardware warranty, remote power cycling & network uptime monitoring",
        ],
        "exc_title": "Not Included (Available on ClaudeOps Managed Plans)",
        "exc_items": [
            "Does NOT include Claude / AI subscriptions or account ban-protection",
            "Does NOT include ClaudeOps Enterprise BGP Dedicated Relay Line",
            "Does NOT include 7×16h / 7×24h AI engineering concierge & toolchain tuning",
            "Does NOT include complimentary 6TB–30TB cloud storage",
        ],
        "upsell_html": 'Want turnkey <strong>Claude subscription + ban-resistant environment + enterprise BGP line + 7×24h ops</strong>? See <a href="./#pricing">ClaudeOps Managed Solo & Enterprise Plans →</a>',
        "trust": "All bare-metal Mac rentals are processed securely via Airwallex Global Billing across 7 currencies, supporting corporate & international cards.",
        "toast_ok": "Airwallex payment succeeded! We will provision your dedicated Mac today and email your access credentials.",
        "loading": "Redirecting to Airwallex Checkout...",
        "home_callout_tag": "BARE-METAL HARDWARE",
        "home_callout_title": "Need a dedicated overseas Mac without Claude subscription (Local LLMs / iOS CI/CD)?",
        "home_callout_desc": "Mac mini (M6 / M4 Pro / M5 Pro) from $209/mo with 12-mo Rent-to-Own; Mac Studio M5 Ultra (96GB+4TB / 512GB+8TB) with monthly billing & 36-mo Rent-to-Own.",
        "home_callout_cta": "Explore Bare-Metal Mac Rental →",
    },
}


def get_copy(slug: str) -> dict:
    if slug in COPY:
        return COPY[slug]
    return COPY["en"]


MAC_RENTAL_CSS = """
    .mr-hero { padding: 72px 0 40px; text-align: center; }
    .mr-eyebrow { display: inline-flex; align-items: center; gap: 8px; padding: 6px 14px; border-radius: 999px; background: rgba(217,119,87,.12); border: 1px solid rgba(217,119,87,.32); color: var(--primary-strong, #e89572); font-size: 12.5px; font-weight: 600; letter-spacing: .02em; margin-bottom: 18px; }
    .mr-hero h1 { font-size: clamp(32px, 4.8vw, 52px); line-height: 1.12; margin: 0 auto 16px; max-width: 820px; letter-spacing: -.02em; }
    .mr-lead { color: var(--muted); font-size: clamp(15px, 1.8vw, 18px); max-width: 740px; margin: 0 auto 28px; line-height: 1.65; }
    .mr-banner { max-width: 960px; margin: 0 auto 28px; padding: 18px 24px; border-radius: 16px; background: linear-gradient(135deg, rgba(16,185,129,.12), rgba(217,119,87,.10)); border: 1px solid rgba(16,185,129,.35); text-align: left; display: flex; flex-direction: column; gap: 6px; }
    .mr-banner strong { color: #6ee7b7; font-size: 15.5px; }
    .mr-banner span { color: var(--text); font-size: 13.5px; opacity: .9; line-height: 1.55; }
    .mr-cur-wrap { display: inline-flex; flex-wrap: wrap; justify-content: center; gap: 6px; padding: 6px; border-radius: 12px; background: var(--surface, #1c1917); border: 1px solid var(--border); margin-top: 8px; }
    .mr-cur-btn { background: transparent; color: var(--muted); border: 0; padding: 6px 12px; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer; transition: .18s; }
    .mr-cur-btn.active { background: var(--primary, #d97757); color: #fff; }
    .mr-sec { padding: 44px 0; }
    .mr-sec-head { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 18px; margin-bottom: 28px; }
    .mr-sec-head h2 { margin: 6px 0 8px; font-size: clamp(24px, 3.2vw, 34px); }
    .mr-sec-head p { margin: 0; color: var(--muted); max-width: 640px; font-size: 14.5px; line-height: 1.6; }
    .mr-toggle { display: inline-flex; gap: 4px; padding: 5px; border-radius: 12px; background: var(--surface, #1c1917); border: 1px solid var(--border); }
    .mr-tbtn { display: inline-flex; align-items: center; gap: 8px; padding: 9px 16px; border-radius: 9px; border: 0; background: transparent; color: var(--muted); font-size: 13.5px; font-weight: 600; cursor: pointer; transition: .18s; }
    .mr-tbtn.active { background: var(--primary, #d97757); color: #fff; }
    .mr-tpill { font-size: 11px; padding: 2px 7px; border-radius: 999px; background: rgba(255,255,255,.16); font-weight: 700; }
    .mr-grid-4 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }
    .mr-grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; }
    @media (max-width: 1120px) { .mr-grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (max-width: 680px) { .mr-grid-4, .mr-grid-2 { grid-template-columns: 1fr; } }
    .mr-card { position: relative; display: flex; flex-direction: column; justify-content: space-between; padding: 22px; border-radius: 18px; background: var(--surface, #1c1917); border: 1px solid var(--border); transition: transform .2s, border-color .2s; }
    .mr-card:hover { transform: translateY(-3px); border-color: rgba(217,119,87,.5); }
    .mr-card.featured { border-color: rgba(217,119,87,.65); box-shadow: 0 18px 48px -20px rgba(217,119,87,.35); }
    .mr-img-box { height: 116px; display: flex; align-items: flex-end; justify-content: center; margin: 6px 0 16px; padding: 10px; border-radius: 12px; background: radial-gradient(ellipse at center bottom, rgba(255,255,255,.09), rgba(255,255,255,.015) 70%); }
    .mr-img-box img { max-height: 92px; width: auto; max-width: 90%; object-fit: contain; filter: drop-shadow(0 12px 18px rgba(0,0,0,.55)); }
    .mr-img-box.studio { height: 146px; }
    .mr-img-box.studio img { max-height: 120px; }
    .mr-badge { display: inline-block; font-size: 11.5px; font-weight: 700; padding: 4px 10px; border-radius: 999px; background: rgba(217,119,87,.14); color: var(--primary-strong, #e89572); margin-bottom: 10px; }
    .mr-card.featured .mr-badge { background: var(--primary, #d97757); color: #fff; }
    .mr-card h3 { margin: 0 0 6px; font-size: 19px; }
    .mr-spec { display: inline-block; font-size: 12.5px; font-weight: 600; color: #e7e5e4; padding: 4px 10px; border-radius: 8px; background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.08); margin-bottom: 10px; }
    .mr-fit { font-size: 13px; color: var(--muted); line-height: 1.5; margin: 0 0 16px; min-height: 40px; }
    .mr-price-row { display: flex; align-items: baseline; gap: 4px; margin-bottom: 4px; }
    .mr-price-row sup { font-size: 16px; font-weight: 700; color: var(--muted); }
    .mr-price-row .amt { font-size: 36px; font-weight: 800; letter-spacing: -.02em; }
    .mr-price-row small { font-size: 13px; color: var(--muted); }
    .mr-subnote { font-size: 12.5px; color: #6ee7b7; margin: 0 0 16px; min-height: 36px; line-height: 1.45; }
    .mr-subnote.rental { color: var(--muted); }
    .mr-list { list-style: none; padding: 0; margin: 0 0 20px; display: flex; flex-direction: column; gap: 8px; font-size: 13px; color: var(--text); opacity: .92; }
    .mr-list li { position: relative; padding-left: 18px; line-height: 1.45; }
    .mr-list li::before { content: "✓"; position: absolute; left: 0; color: #34d399; font-weight: 700; }
    .mr-actions { display: flex; flex-direction: column; gap: 8px; }
    .mr-actions .btn { width: 100%; justify-content: center; text-align: center; }
    .mr-sub-link { text-align: center; font-size: 12.5px; color: var(--muted); text-decoration: none; padding: 4px; }
    .mr-sub-link:hover { color: var(--primary-strong, #e89572); }
    .mr-rules-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; margin-top: 22px; }
    @media (max-width: 780px) { .mr-rules-grid { grid-template-columns: 1fr; } }
    .mr-rule-box { padding: 22px 24px; border-radius: 16px; background: var(--surface, #1c1917); border: 1px solid var(--border); }
    .mr-rule-box.exc { border-color: rgba(245,158,11,.28); }
    .mr-rule-box h3 { margin: 0 0 14px; font-size: 16.5px; }
    .mr-rule-box ul { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 10px; font-size: 13.5px; color: var(--muted); line-height: 1.55; }
    .mr-rule-box li { padding-left: 22px; position: relative; }
    .mr-rule-box.inc li::before { content: "✓"; position: absolute; left: 0; color: #34d399; font-weight: 700; }
    .mr-rule-box.exc li::before { content: "✕"; position: absolute; left: 0; color: #f59e0b; font-weight: 700; }
    .mr-upsell { margin-top: 20px; padding: 16px 20px; border-radius: 12px; background: rgba(217,119,87,.09); border: 1px solid rgba(217,119,87,.25); font-size: 14px; text-align: center; }
    .mr-upsell a { color: var(--primary-strong, #e89572); font-weight: 700; text-decoration: none; }
    .mr-toast { position: fixed; top: 82px; left: 50%; transform: translateX(-50%); z-index: 9999; background: #065f46; color: #ecfdf5; border: 1px solid #34d399; padding: 12px 20px; border-radius: 12px; font-size: 14px; font-weight: 600; box-shadow: 0 12px 30px rgba(0,0,0,.45); display: none; max-width: 92vw; }
    .btn.is-loading { opacity: .75; pointer-events: none; }
"""


def render_mac_rental(loc: dict, d: dict, shared: dict, base_css: str, helpers: dict) -> str:
    slug = loc["slug"]
    cp = get_copy(slug)
    asset_prefix = "" if loc["is_root"] else "../"
    def_cur = "USD"
    mr_prices = shared["mac_rental"]
    cur_data = mr_prices[def_cur]
    sym = cur_data["sym"]

    hreflang_block = helpers["build_hreflang_tags"](loc, "mac-rental.html")
    gfont_block = helpers["build_google_font_links"](loc)
    switcher_html = helpers["build_lang_switcher_html"](loc, d["nav"]["lang_aria"], "mac-rental.html")
    switcher_js = helpers["build_lang_switcher_js"](slug)

    cur_btns = "\n".join(
        f'          <button type="button" class="mr-cur-btn{" active" if c == def_cur else ""}" data-cur="{c}">{c}</button>'
        for c in ("USD", "CNY", "AUD", "EUR", "SGD", "CAD", "NZD")
    )

    mini_cards_html = []
    for card in cp["mini_cards"]:
        sku = card["sku"]
        pd = cur_data[sku]
        f_cls = "mr-card featured" if card.get("featured") else "mr-card"
        b_cls = "btn btn-primary" if card.get("featured") else "btn btn-ghost"
        lis = "".join(f"<li>{esc(x)}</li>" for x in card["features"])
        href = f"/api/airwallex/checkout?plan={sku}_yr_{def_cur}&locale={slug}"
        subnote = cp["billed_yr"].format(sym=sym, total=fmt_num(pd["yr_total"]))
        mini_cards_html.append(
            f'          <article class="{f_cls}" data-sku="{sku}" data-kind="mini">\n'
            f'            <div>\n'
            f'              <span class="mr-badge">{esc(card["badge"])}</span>\n'
            f'              <div class="mr-img-box"><img src="{asset_prefix}assets/mac-rental/mac-mini-tile.png" alt="{esc(card["name"])}" loading="lazy"></div>\n'
            f'              <h3>{esc(card["name"])}</h3>\n'
            f'              <div class="mr-spec">{esc(card["spec"])}</div>\n'
            f'              <p class="mr-fit">{esc(card["fit"])}</p>\n'
            f'              <div class="mr-price-row"><sup data-sym>{esc(sym)}</sup><span class="amt" data-amt>{fmt_num(pd["yr_mo"])}</span><small>{esc(cp["per_mo"])}</small></div>\n'
            f'              <p class="mr-subnote" data-subnote>{esc(subnote)}</p>\n'
            f'              <ul class="mr-list">{lis}</ul>\n'
            f'            </div>\n'
            f'            <div class="mr-actions">\n'
            f'              <a class="{b_cls}" data-awx-btn href="{esc(href)}">{esc(cp["btn_airwallex"])}</a>\n'
            f'            </div>\n'
            f'          </article>'
        )

    studio_cards_html = []
    for card in cp["studio_cards"]:
        sku = card["sku"]
        pd = cur_data[sku]
        f_cls = "mr-card featured" if card.get("featured") else "mr-card"
        b_cls = "btn btn-primary" if card.get("featured") else "btn btn-ghost"
        lis = "".join(f"<li>{esc(x)}</li>" for x in card["features"])
        href = f"/api/airwallex/checkout?plan={sku}_mo_{def_cur}&locale={slug}"
        subnote = cp["billed_studio_mo"].format(sym=sym, total=fmt_num(pd["mo"]))
        studio_cards_html.append(
            f'          <article class="{f_cls}" data-sku="{sku}" data-kind="studio">\n'
            f'            <div>\n'
            f'              <span class="mr-badge">{esc(card["badge"])}</span>\n'
            f'              <div class="mr-img-box studio"><img src="{asset_prefix}assets/mac-rental/mac-studio-tile.png" alt="{esc(card["name"])}" loading="lazy"></div>\n'
            f'              <h3>{esc(card["name"])}</h3>\n'
            f'              <div class="mr-spec">{esc(card["spec"])}</div>\n'
            f'              <p class="mr-fit">{esc(card["fit"])}</p>\n'
            f'              <div class="mr-price-row"><sup data-sym>{esc(sym)}</sup><span class="amt" data-amt>{fmt_num(pd["mo"])}</span><small>{esc(cp["per_mo"])}</small></div>\n'
            f'              <p class="mr-subnote" data-subnote>{esc(subnote)}</p>\n'
            f'              <ul class="mr-list">{lis}</ul>\n'
            f'            </div>\n'
            f'            <div class="mr-actions">\n'
            f'              <a class="{b_cls}" data-awx-btn href="{esc(href)}">{esc(cp["btn_airwallex"])}</a>\n'
            f'              <a class="mr-sub-link" href="mailto:jason2023zhang@gmail.com?subject={esc(card["name"])}%20({esc(card["spec"])})">{esc(cp["btn_contact"])}</a>\n'
            f'            </div>\n'
            f'          </article>'
        )

    inc_lis = "".join(f"<li>{esc(x)}</li>" for x in cp["inc_items"])
    exc_lis = "".join(f"<li>{esc(x)}</li>" for x in cp["exc_items"])
    prices_json = json.dumps(mr_prices, ensure_ascii=False, separators=(",", ":"))
    tpl_json = json.dumps({
        "yr": cp["billed_yr"],
        "qtr": cp["billed_qtr"],
        "mo": cp["billed_studio_mo"],
        "studio_yr": cp["billed_studio_yr"],
        "loading": cp["loading"],
        "btn": cp["btn_airwallex"],
        "locale": slug,
    }, ensure_ascii=False, separators=(",", ":"))

    return f"""<!DOCTYPE html>
<html lang="{loc["html_lang"]}" dir="{loc["dir"]}">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(cp["title"])}</title>
  <meta name="description" content="{esc(cp["desc"])}">
  <meta name="author" content="Zaokit AI">
{hreflang_block}
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{loc["og_locale"]}">
  <meta property="og:site_name" content="Zaokit ClaudeOps">
  <meta property="og:title" content="{esc(cp["title"])}">
  <meta property="og:description" content="{esc(cp["desc"])}">
  <meta property="og:url" content="{helpers["page_abs_url"](loc, "mac-rental.html")}">
  <meta name="theme-color" content="#141210">
  <link rel="icon" href="{asset_prefix}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{asset_prefix}favicon-32x32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{asset_prefix}apple-touch-icon.png">
{gfont_block}
  <style>
{base_css}
{helpers["LANG_SWITCHER_CSS"]}
{MAC_RENTAL_CSS}
  </style>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-0GDE6TX65P"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-0GDE6TX65P');</script>
  <script defer src="https://cloud.umami.is/script.js" data-website-id="0731cafa-79de-46ca-bbeb-4e1bf6a04fda"></script>
</head>

<body id="top">
  <div id="mr-toast" class="mr-toast" role="status">{esc(cp["toast_ok"])}</div>
  <header class="site-header">
    <div class="container nav-wrap">
      <a class="brand" href="./">
        <span class="brand-mark" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l1.9 6.1L20 10l-6.1 1.9L12 18l-1.9-6.1L4 10l6.1-1.9z"/></svg>
        </span>
        {esc(d["nav"]["brand"])}
      </a>
      <ul class="nav-links">
        <li><a href="./">{esc(cp["back_home"])}</a></li>
        <li><a href="#mac-mini">Mac mini</a></li>
        <li><a href="#mac-studio">Mac Studio</a></li>
        <li><a href="#scope">{esc(cp["rules_tag"])}</a></li>
      </ul>
      <div class="header-right">
        {switcher_html}
      </div>
    </div>
  </header>

  <main>
    <section class="mr-hero">
      <div class="container">
        <div class="mr-eyebrow">{esc(cp["eyebrow"])}</div>
        <h1>{esc(cp["h1"])}</h1>
        <p class="mr-lead">{esc(cp["lead"])}</p>
        <div class="mr-banner">
          <strong>{esc(cp["banner_title"])}</strong>
          <span>{esc(cp["banner_sub"])}</span>
        </div>
        <div class="mr-cur-wrap" role="group" aria-label="Currency">
{cur_btns}
        </div>
      </div>
    </section>

    <section class="mr-sec" id="mac-mini">
      <div class="container">
        <div class="mr-sec-head">
          <div>
            <p class="section-tag">{esc(cp["mini_tag"])}</p>
            <h2>{esc(cp["mini_h2"])}</h2>
            <p>{esc(cp["mini_sub"])}</p>
          </div>
          <div class="mr-toggle" id="mini-toggle" role="tablist">
            <button type="button" class="mr-tbtn active" data-mini-cycle="yr">{esc(cp["tab_yr"])} <span class="mr-tpill">{esc(cp["tab_yr_pill"])}</span></button>
            <button type="button" class="mr-tbtn" data-mini-cycle="qtr">{esc(cp["tab_qtr"])} <span class="mr-tpill">{esc(cp["tab_qtr_pill"])}</span></button>
          </div>
        </div>
        <div class="mr-grid-4">
{chr(10).join(mini_cards_html)}
        </div>
      </div>
    </section>

    <section class="mr-sec section-alt" id="mac-studio">
      <div class="container">
        <div class="mr-sec-head">
          <div>
            <p class="section-tag">{esc(cp["studio_tag"])}</p>
            <h2>{esc(cp["studio_h2"])}</h2>
            <p>{esc(cp["studio_sub"])}</p>
          </div>
          <div class="mr-toggle" id="studio-toggle" role="tablist">
            <button type="button" class="mr-tbtn active" data-studio-cycle="mo">{esc(cp["tab_mo"])} <span class="mr-tpill">{esc(cp["tab_mo_pill"])}</span></button>
            <button type="button" class="mr-tbtn" data-studio-cycle="yr">{esc(cp["tab_studio_yr"])} <span class="mr-tpill">{esc(cp["tab_studio_yr_pill"])}</span></button>
          </div>
        </div>
        <div class="mr-grid-2">
{chr(10).join(studio_cards_html)}
        </div>
      </div>
    </section>

    <section class="mr-sec" id="scope">
      <div class="container">
        <p class="section-tag">{esc(cp["rules_tag"])}</p>
        <h2 style="margin:6px 0 0;font-size:clamp(22px,3vw,30px)">{esc(cp["rules_h2"])}</h2>
        <div class="mr-rules-grid">
          <div class="mr-rule-box inc">
            <h3>{esc(cp["inc_title"])}</h3>
            <ul>{inc_lis}</ul>
          </div>
          <div class="mr-rule-box exc">
            <h3>{esc(cp["exc_title"])}</h3>
            <ul>{exc_lis}</ul>
          </div>
        </div>
        <div class="mr-upsell">{cp["upsell_html"]}</div>
        <div class="stripe-trust" style="margin-top:24px">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0110 0v4"/></svg>
          <span>{esc(cp["trust"])}</span>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container foot-inner">
      <div>{esc(d["legal_common"]["footer_copy"])}</div>
      <div class="foot-legal"><a href="./">{esc(cp["back_home"])}</a><a href="terms.html">{esc(d["footer"]["terms"])}</a><a href="refund.html">{esc(d["footer"]["refund"])}</a><a href="privacy.html">{esc(d["footer"]["privacy"])}</a></div>
    </div>
  </footer>

  <script>
  (function(){{
    var PRICES = {prices_json};
    var TPL = {tpl_json};
    var cur = 'USD';
    var miniCycle = 'yr';
    var studioCycle = 'mo';

    try {{
      var saved = localStorage.getItem('claudeops_currency');
      if (saved && PRICES[saved]) cur = saved;
    }} catch (e) {{}}

    function fmt(n) {{ return Math.round(n).toLocaleString('en-US'); }}

    function render() {{
      var cd = PRICES[cur] || PRICES.USD;
      var sym = cd.sym;
      document.querySelectorAll('.mr-cur-btn').forEach(function(b){{
        b.classList.toggle('active', b.dataset.cur === cur);
      }});
      document.querySelectorAll('[data-mini-cycle]').forEach(function(b){{
        b.classList.toggle('active', b.dataset.miniCycle === miniCycle);
      }});
      document.querySelectorAll('[data-studio-cycle]').forEach(function(b){{
        b.classList.toggle('active', b.dataset.studioCycle === studioCycle);
      }});
      document.querySelectorAll('.mr-card[data-sku]').forEach(function(card){{
        var sku = card.dataset.sku;
        var kind = card.dataset.kind;
        var pd = cd[sku];
        if (!pd) return;
        var symEl = card.querySelector('[data-sym]');
        var amtEl = card.querySelector('[data-amt]');
        var subEl = card.querySelector('[data-subnote]');
        var btn = card.querySelector('[data-awx-btn]');
        if (symEl) symEl.textContent = sym;
        var cycle, moVal, totalVal, tplStr;
        if (kind === 'mini') {{
          cycle = miniCycle;
          if (cycle === 'yr') {{
            moVal = pd.yr_mo; totalVal = pd.yr_total; tplStr = TPL.yr;
            subEl.classList.remove('rental');
          }} else {{
            moVal = pd.qtr_mo; totalVal = pd.qtr_total; tplStr = TPL.qtr;
            subEl.classList.add('rental');
          }}
        }} else {{
          cycle = studioCycle;
          if (cycle === 'yr') {{
            moVal = pd.yr_mo; totalVal = pd.yr_total; tplStr = TPL.studio_yr;
            subEl.classList.remove('rental');
          }} else {{
            moVal = pd.mo; totalVal = pd.mo; tplStr = TPL.mo;
            subEl.classList.remove('rental');
          }}
        }}
        if (amtEl) amtEl.textContent = fmt(moVal);
        if (subEl) subEl.textContent = tplStr.replace('{{sym}}', sym).replace('{{total}}', fmt(totalVal));
        if (btn) btn.setAttribute('href', '/api/airwallex/checkout?plan=' + sku + '_' + cycle + '_' + cur + '&locale=' + TPL.locale);
      }});
    }}

    document.querySelectorAll('.mr-cur-btn').forEach(function(b){{
      b.addEventListener('click', function(){{
        cur = b.dataset.cur;
        try {{ localStorage.setItem('claudeops_currency', cur); }} catch (e) {{}}
        render();
      }});
    }});
    document.querySelectorAll('[data-mini-cycle]').forEach(function(b){{
      b.addEventListener('click', function(){{ miniCycle = b.dataset.miniCycle; render(); }});
    }});
    document.querySelectorAll('[data-studio-cycle]').forEach(function(b){{
      b.addEventListener('click', function(){{ studioCycle = b.dataset.studioCycle; render(); }});
    }});

    // One-click Airwallex checkout (same tab, zero pop-up block, automatic retry)
    document.addEventListener('click', function(ev){{
      var a = ev.target.closest('a[data-awx-btn]');
      if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
      ev.preventDefault();
      if (a.classList.contains('is-loading')) return;
      var url = a.getAttribute('href');
      var orig = a.textContent;
      a.classList.add('is-loading');
      a.textContent = TPL.loading;
      fetch(url, {{ method: 'POST', headers: {{ 'Accept': 'application/json' }} }})
        .then(function(r){{ return r.json().then(function(j){{ return {{ ok: r.ok, j: j }}; }}); }})
        .then(function(res){{
          if (res.ok && res.j && res.j.url) {{
            window.location.href = res.j.url;
          }} else {{
            window.location.href = url;
          }}
        }})
        .catch(function(){{
          a.classList.remove('is-loading');
          a.textContent = orig;
          window.location.href = url;
        }});
    }});

    if (location.search.indexOf('checkout=success') !== -1) {{
      var t = document.getElementById('mr-toast');
      if (t) {{
        t.style.display = 'block';
        setTimeout(function(){{ t.style.display = 'none'; }}, 8000);
      }}
    }}

    render();
  }})();
  </script>
{switcher_js}
</body>

</html>
"""
