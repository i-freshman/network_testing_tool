#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""终端探测交换机端口 Skill (LLDP/CDP)"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from skills.base_skill import BaseSkill


class LldpDiscoverySkill(BaseSkill):
    """终端探测交换机端口 Skill"""

    def get_metadata(self):
        return {
            "name": "lldp_discovery",
            "display_name": "链路探测（LLDP/CDP）",
            "description": "通过 LLDP/CDP 协议探测本机接入的交换机名称、端口号、管理IP、VLAN等信息",
            "category": "advanced",
            "keywords": [
                "lldp", "cdp", "链路探测", "交换机", "端口", "探测",
                "终端探测", "接入", "哪个口", "哪个端口", "交换机端口",
                "链路发现", "设备探测", "网络拓扑"
            ],
            "parameters": [],
            "examples": [
                "链路探测",
                "探测交换机端口",
                "我接的哪个交换机口",
                "LLDP探测",
                "CDP探测",
                "终端探测交换机"
            ],
            "requires_admin": True,
            "requires_ui": True
        }

    def execute(self) -> str:
        """引导用户使用链路探测功能"""
        # 若 toolkit 可用，尝试直接切换到链路探测标签页
        if self.toolkit and hasattr(self.toolkit, 'switch_tab'):
            try:
                # 链路探测 tab 索引为 22（可能因版本不同而偏移，先尝试）
                nb = getattr(self.toolkit, 'notebook', None)
                if nb:
                    tab_count = nb.index('end')
                    for i in range(tab_count):
                        tab_text = nb.tab(i, 'text')
                        if '链路探测' in tab_text or 'lldp' in tab_text.lower():
                            self.toolkit.root.after(0, lambda idx=i: self.toolkit.switch_tab(idx))
                            return (
                                "🔌 已为您切换到「链路探测」标签页。\n\n"
                                "请按以下步骤操作：\n"
                                "1. 在「监听网卡」下拉框选择要监听的网卡（默认「全部网卡」）\n"
                                "2. 点击「🚀 开始扫描」按钮\n"
                                "3. 等待交换机发送 LLDP/CDP 报文（通常 30 秒内即可收到）\n"
                                "4. 收到报文后自动显示：交换机名称、接入端口、管理IP、VLAN 等信息\n\n"
                                "⚠️ 注意：需以管理员权限运行本程序，且交换机需开启 LLDP 或 CDP 功能。"
                            )
            except Exception:
                pass

        return (
            "🔌 终端探测交换机端口（LLDP/CDP）\n\n"
            "此功能通过抓取 LLDP/CDP 数据包，自动识别本机接入的交换机信息。\n\n"
            "使用方式：\n"
            "1. 切换到左侧菜单「📦 网络分析」→「🔌 链路探测」\n"
            "2. 在「监听网卡」下拉框中选择要监听的网卡\n"
            "3. 点击「🚀 开始扫描」按钮\n"
            "4. 等待收到交换机广播的 LLDP/CDP 报文\n"
            "5. 自动显示：交换机名称、接入端口号、MAC地址、管理IP、VLAN 等详情\n\n"
            "可探测信息：\n"
            "• 协议类型：LLDP (802.1AB) 或 CDP (Cisco)\n"
            "• 交换机名称（System Name）\n"
            "• 接入端口号（Port ID）\n"
            "• 设备 MAC 地址（Chassis ID）\n"
            "• 管理 IP 地址\n"
            "• 接入 VLAN\n"
            "• TTL 存活时间\n\n"
            "⚠️ 需要管理员权限运行，且交换机须开启 LLDP 或 CDP 功能。"
        )

    def match_query(self, query: str) -> float:
        """增强匹配：识别交换机/端口/链路相关问题"""
        q = query.lower()
        high_keywords = ["lldp", "cdp", "链路探测", "交换机端口", "接的哪个口", "哪个端口", "终端探测"]
        if any(kw in q for kw in high_keywords):
            return 0.97
        mid_keywords = ["交换机", "探测", "端口", "接入", "链路"]
        if sum(1 for kw in mid_keywords if kw in q) >= 2:
            return 0.85
        return super().match_query(query)
