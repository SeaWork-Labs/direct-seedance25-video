#!/usr/bin/env python3
"""Deterministic structure audit for Seedance 2.5 prompt drafts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


MAX_PROMPT_CHARS = 5000


COMMON_RULES = {
    "画幅": r"(?:16\s*:\s*9|9\s*:\s*16|1\s*:\s*1|4\s*:\s*3|21\s*:\s*9)",
    "时间或乐句": r"(?:\d+(?:\.\d+)?\s*[—–\-~至]\s*\d+(?:\.\d+)?\s*秒|八拍|乐句|总时长)",
    "起幅": r"(?:起幅|起点|开场|镜头从)",
    "空间站位": r"(?:画面左|画面右|前景|中景|后景|位于|站在|距离|朝向)",
    "动作顺序": r"(?:先|随后|然后|最后|起始|发力|换重|接触)",
    "镜头运动": r"(?:镜头|摄影机).{0,36}(?:移动|推进|推近|后拉|拉远|横移|跟随|环绕|升高|抬升|下降|固定|停)",
    "焦点": r"(?:焦点|对焦|景深|锁定.*眼睛)",
    "最终落点": r"(?:最终|结尾|落点|停在|停住|定格)",
    "声音": r"(?:同期声|音效|音乐|BGM|无对白|无背景音乐|环境声|VO|OS)",
    "约束": r"(?:禁止|生成约束|保持.*不变|不得|不增|不出现)",
}

MODE_RULES = {
    "general": {},
    "one-take": {
        "一镜到底声明": r"(?:一镜到底|长镜头|无剪辑)",
        "连续路线": r"(?:路线|路径|穿过|跟随|引导|换轴|擦镜|遮挡)",
        "速度变化": r"(?:加速|减速|速度|快运动|慢动作)",
    },
    "short-drama": {
        "人物关系": r"(?:角色|人物).{0,30}(?:关系|距离|位置|朝向|位于)",
        "台词归属": r"(?:清楚口型|台词|VO|OS|无对白)",
        "强信息反应": r"(?:反应|视线|吸气|吞咽|抿唇|下颌|重心)",
    },
    "action": {
        "起势": r"(?:起势|准备|支撑脚|起始姿态)",
        "发力": r"(?:发力|蹬地|力量经|重心)",
        "接触": r"(?:接触|击中|碰撞|格挡|落地)",
        "反馈": r"(?:反馈|受力|后退|震动|偏转|碎裂)",
        "结果": r"(?:结果|新站位|停稳|倒地|胜负|回收)",
        "对手与方向": r"(?:对手|角色A|角色B).{0,50}(?:方向|左前|右前|左后|右后|距离)",
    },
    "dance": {
        "支撑点": r"(?:支撑脚|承重点|足底|脚掌|前掌|脚跟)",
        "重心": r"重心",
        "节拍": r"(?:BPM|拍号|八拍|乐句|强拍|拍点)",
        "关节链": r"(?:动力起点|关节|传至|肩|肘|腕|髋|膝)",
        "定点回收": r"(?:定点|回收|缓冲|最终姿态)",
        "全身可读": r"(?:全身|双脚|地面接触)",
    },
    "fpv": {
        "FPV声明": r"(?:FPV|穿越机)",
        "飞行起点": r"(?:起点|起幅).{0,45}(?:高度|朝向|位置|坐标)",
        "连续通道": r"(?:通道|门洞|桥洞|窗洞|钢架|沿.*飞行|穿过)",
        "姿态转向": r"(?:滚转|偏航|俯仰|入弯|出弯|环绕)",
        "速度曲线": r"(?:初速|加速|减速|速度|高速|中速|悬停)",
        "安全终点": r"(?:稳定停住|停止构图|不撞击|不穿体|最终特写)",
    },
}

PLACEHOLDER_PATTERNS = (
    r"\b(?:TODO|TBD|PLACEHOLDER)\b",
    r"\[[^\]\n]{1,80}\]",
    r"<[^>\n]{1,80}>",
)


def read_text(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def strip_negated_term_lists(text: str, terms: str) -> str:
    term = rf"(?:{terms})"
    return re.sub(
        rf"(?:无|没有|不是|并非|非|不含|不使用|不出现|不要|禁止|不得)\s*"
        rf"(?:任何|一切|所有)?\s*{term}"
        rf"(?:\s*(?:、|,|，|/|或|和|及)\s*{term})*",
        "",
        text,
        flags=re.IGNORECASE,
    )


def add_missing_rules(text: str, rules: dict[str, str], warnings: list[str]) -> None:
    for label, pattern in rules.items():
        if not re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL):
            warnings.append(f"缺少或未明确：{label}")


def audit_timeline(
    text: str, duration: float | None, failures: list[str], warnings: list[str]
) -> list[tuple[float, float]]:
    ranges = [
        (float(start), float(end))
        for start, end in re.findall(
            r"(\d+(?:\.\d+)?)\s*[—–\-~至]\s*(\d+(?:\.\d+)?)\s*秒", text
        )
    ]
    for index, (start, end) in enumerate(ranges, start=1):
        if start >= end:
            failures.append(f"时间段{index}起止无效：{start:g}–{end:g}秒")
    for index in range(1, len(ranges)):
        previous = ranges[index - 1]
        current = ranges[index]
        if current[0] < previous[1] - 1e-6:
            failures.append(
                f"时间段重叠：{previous[0]:g}–{previous[1]:g}秒 与 "
                f"{current[0]:g}–{current[1]:g}秒"
            )
        elif current[0] > previous[1] + 1e-6:
            warnings.append(
                f"时间段存在空档：{previous[1]:g}–{current[0]:g}秒"
            )
    if ranges:
        effective_duration = duration
        if effective_duration is None and "延长" not in text:
            effective_duration = 30.0
        if effective_duration is not None:
            if ranges[0][0] > 0:
                warnings.append(f"时间轴未从0秒开始：首段从{ranges[0][0]:g}秒开始")
            if ranges[-1][1] > effective_duration + 1e-6:
                failures.append(
                    f"时间轴超过设定时长：末段到{ranges[-1][1]:g}秒，"
                    f"设定{effective_duration:g}秒"
                )
            elif ranges[-1][1] < effective_duration - 1e-6:
                warnings.append(
                    f"时间轴未覆盖完整时长：末段到{ranges[-1][1]:g}秒，"
                    f"设定{effective_duration:g}秒"
                )
    return ranges


def audit_references(text: str, failures: list[str], warnings: list[str]) -> None:
    limits = {"图片": 30, "视频": 10, "音频": 10}
    for kind, limit in limits.items():
        indices = [
            int(value)
            for value in re.findall(rf"@{kind}\s*(\d+)", text, flags=re.IGNORECASE)
        ]
        if indices and max(indices) > limit:
            failures.append(f"@{kind}编号超过官方单次上限：{max(indices)} > {limit}")
    if re.search(r"@(?:图片|视频|音频|白模)\s*\d+", text):
        if not re.search(r"(?:负责|仅参考|锁定|来自|不继承|保持)", text):
            warnings.append("出现参考素材，但未声明素材职责或不继承项")


def audit_conflicts(text: str, failures: list[str], warnings: list[str]) -> None:
    true_take_terms = (
        r"一镜到底|无剪辑|真正连续长镜|全程连续拍摄|单次连续长镜"
    )
    one_take_text = strip_negated_term_lists(text, true_take_terms)
    transition_text = strip_negated_term_lists(
        text,
        r"明确切镜|切镜|硬切|跳切|多镜头切换|剪辑|转场|隐藏切口|"
        r"隐藏剪辑|拼接|接缝|无缝转场",
    )
    declares_true_take = bool(
        re.search(
            r"(?:一镜到底|无剪辑|真正连续长镜|全程连续拍摄|单次连续长镜)",
            one_take_text,
        )
    ) and not bool(re.search(r"伪一镜", text))
    if declares_true_take and re.search(
        r"(?:明确切镜|切到|硬切|跳切|多镜头切换|剪辑为|转场到)",
        transition_text,
    ):
        failures.append("同时声明一镜到底/无剪辑与明确切镜")
    true_take = declares_true_take
    if true_take and re.search(
        r"(?:隐藏切口|隐藏剪辑|通过.{0,12}拼接|利用.{0,12}接缝|无缝转场)",
        transition_text,
    ):
        failures.append("真正连续长镜包含隐藏切口、拼接或接缝")
    if "无对白" in text and re.search(r"(?:同期台词|清楚口型|台词[：:])", text):
        failures.append("同时声明无对白与同期台词/口型")
    if re.search(r"全程深景深", text) and re.search(r"全程浅景深", text):
        failures.append("同时要求全程深景深与全程浅景深")
    if re.search(r"(?:随机|自动).*字幕", text) and "禁止" not in text:
        warnings.append("疑似要求生成随机/自动字幕，请确认是否为误写")
    if re.search(r"(?:全部|所有).{0,8}参考.{0,8}(?:全部|所有)", text):
        warnings.append("参考职责过于宽泛，建议逐项声明素材用途")
    for match in re.finditer(
        r"(?:清晰|清楚|可读).{0,8}(?:标题|文字|字幕|聊天|界面|招牌)", text
    ):
        window = text[max(0, match.start() - 80) : match.end() + 80]
        prefix = text[max(0, match.start() - 24) : match.start()]
        if re.search(r"(?:禁止|不得|不出现|不生成|无)\s*$", prefix):
            continue
        if not re.search(r"(?:用户锁定|原文|一字不改|精确文字|明确要求)", window):
            warnings.append("出现可读画面文字，但附近未说明这是用户锁定原文")
            break


def audit_dialogue(text: str, mode: str, warnings: list[str]) -> None:
    dialogue_matches = list(
        re.finditer(r"(?:台词|同期)[^。\n]{0,24}[“\"][^”\"\n]+[”\"]", text)
    )
    has_quoted_dialogue = bool(dialogue_matches)
    if has_quoted_dialogue and "口型" not in text and mode == "short-drama":
        warnings.append("检测到同期台词，但未明确口型主镜")
    if has_quoted_dialogue and "反应" not in text and mode == "short-drama":
        warnings.append("检测到同期台词，但未明确强信息后的反应承载")
    if has_quoted_dialogue and mode == "short-drama":
        suffix = text[dialogue_matches[-1].end() : dialogue_matches[-1].end() + 500]
        if not re.search(
            r"(?:台词已说完|台词结束|口型结束|说完|等待回应|等待回答|"
            r"尚未回答|未回答|保持沉默|不再回答|对话边界|话音落下|"
            r"话音停下|收住话音|闭口|不再说话|结束发言)",
            suffix,
        ):
            warnings.append("最后一句同期台词后未明确已说完、等待或未回答等对话边界")


def audit_third_person(text: str, warnings: list[str]) -> None:
    third_person_pattern = (
        r"(?:第三人|第三者|第三方|角色C|人物C|"
        r"(?:背景|后景)(?:中|里的|的)?(?:人物|角色|服务员|店员|路人|"
        r"乘客|同学|旁观者|群演))"
    )
    reaction_pattern = (
        r"(?:反应|抬眼|抬头|转头|停住|停下|动作中断|后退|愣住|"
        r"看向|看过来|放下|皱眉)"
    )
    trigger_pattern = (
        r"(?:闻言|说到[‘'“\"]|当.{0,32}时|听到.{0,24}(?:后|时)|"
        r"看到.{0,24}(?:后|时)|随着.{0,24}(?:声|响)|由.{0,24}触发|"
        r"在.{0,24}(?:接触|落地|关门|响起)的?瞬间)"
    )
    clauses = [
        clause.strip()
        for clause in re.split(r"[，,。；;\n]+", text)
        if clause.strip()
    ]

    def prior_clause_supplies_trigger(index: int) -> bool:
        if index <= 0:
            return False
        previous = clauses[index - 1].rstrip("，,。；;\n ")
        return bool(
            re.search(trigger_pattern, previous)
            and re.search(r"(?:时|后|瞬间)$", previous)
        )

    for index, clause in enumerate(clauses):
        if not re.search(third_person_pattern, clause):
            continue
        if re.search(reaction_pattern, clause):
            reaction_match = re.search(reaction_pattern, clause)
            trigger_match = re.search(trigger_pattern, clause)
            trigger_precedes_reaction = bool(
                trigger_match
                and reaction_match
                and trigger_match.start() < reaction_match.start()
            )
            if trigger_precedes_reaction or prior_clause_supplies_trigger(index):
                continue
            warnings.append("第三人/背景人物出现反应，但未绑定到指定词、动作或声源")
            break
        if index + 1 >= len(clauses):
            continue
        following = clauses[index + 1]
        continues_same_person = bool(
            re.match(r"(?:(?:随后|接着|此时)\s*)?(?:他|她|其|该人物)?", following)
            and not re.search(r"(?:角色|人物)[AB]|女生|男生|主角", following)
        )
        if (
            continues_same_person
            and re.search(reaction_pattern, following)
            and not re.search(trigger_pattern, clause + following)
        ):
            warnings.append("第三人/背景人物出现反应，但未绑定到指定词、动作或声源")
            break


def audit_optics(
    text: str, mode: str, failures: list[str], warnings: list[str]
) -> None:
    focal_lengths = {
        int(value) for value in re.findall(r"(?<!\d)(\d{1,3})\s*mm\b", text)
    }
    t_stops = {
        float(value) for value in re.findall(r"\bT\s*(\d(?:\.\d+)?)\b", text)
    }
    true_take_text = strip_negated_term_lists(
        text,
        r"单次一镜到底|一镜到底|无剪辑|无切镜|真正连续长镜|"
        r"全程连续拍摄|单次连续长镜",
    )
    is_true_take = mode == "one-take" and bool(
        re.search(
            r"(?:单次一镜到底|一镜到底|无剪辑|无切镜|真正连续长镜|"
            r"全程连续拍摄|单次连续长镜)",
            true_take_text,
        )
    ) and not bool(re.search(r"伪一镜", text))
    if is_true_take and len(focal_lengths) > 1:
        failures.append(
            "真正连续长镜出现多个精确焦段："
            + ", ".join(f"{value}mm" for value in sorted(focal_lengths))
        )
    if is_true_take and len(t_stops) > 1:
        failures.append(
            "真正连续长镜出现多个T值："
            + ", ".join(f"T{value:g}" for value in sorted(t_stops))
        )

    streak_text = strip_negated_term_lists(
        text,
        r"横向拉丝|拉丝横光|水平拉丝|horizontal streak",
    )
    source_text = re.sub(
        r"(?:无|没有|不存在|不含|不出现|看不见|不可见)\s*(?:任何)?\s*"
        r"(?:镜内|画内|入镜)?\s*(?:可见)?\s*"
        r"(?:光源|亮源|高光|反光|太阳|灯光?|霓虹灯?|火焰)",
        "",
        text,
    )
    source_text = re.sub(
        r"(?:画外|镜外|场外|画面外|镜头外).{0,24}"
        r"(?:光源|亮源|太阳|车灯|灯光?|霓虹灯?|火焰|反光|高光)",
        "",
        source_text,
    )
    source_pattern = (
        r"(?:(?:镜内|画内|入镜|清晰可见).{0,20}"
        r"(?:光源|亮源|太阳|车灯|灯光?|霓虹灯?|火焰|反光|高光)|"
        r"(?:太阳|车灯|灯光|霓虹灯?|火焰).{0,16}"
        r"(?:进入镜内|进入镜头|直射镜头|入镜|清晰可见)|"
        r"强(?:擦掠|掠射)反光|强反射高光|"
        r"窗(?!帘)(?:外|边|口|玻璃).{0,16}(?:太阳|亮光|反光))"
    )
    if re.search(
        r"(?:横向拉丝|拉丝横光|水平拉丝|horizontal streak)",
        streak_text,
        flags=re.IGNORECASE,
    ) and not re.search(source_pattern, source_text, flags=re.IGNORECASE):
        warnings.append("使用横向拉丝，但未指定镜内可见亮源或强掠射反光")


def audit_generation_groups(text: str, warnings: list[str]) -> None:
    markers = list(
        re.finditer(
            r"(?m)^(?:#{1,6}\s*)?(?:第\s*(?:\d+|[一二三四五六七八九十]+)\s*组|"
            r"生成组\s*(?:\d+|[一二三四五六七八九十]+))[^\n]*",
            text,
        )
    )
    if len(markers) < 2:
        return
    for index, marker in enumerate(markers):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(text)
        segment = text[marker.end() : end]
        label = marker.group(0).strip("# ")
        if not re.search(
            r"(?:最终|镜尾|终态|停在|停稳|台词已说完|等待回应|尚未回答)",
            segment,
        ):
            warnings.append(f"{label}未明确闭合终态")
        if index > 0 and not re.search(
            r"(?:承接|沿用|从.{0,32}继续|起始状态|始态|原本|开始时|上组终态)",
            segment,
        ):
            warnings.append(f"{label}未说明如何承接上一组终态")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Audit a Seedance 2.5 prompt for structure and obvious conflicts."
    )
    parser.add_argument("prompt", help="UTF-8 prompt file, or - for stdin")
    parser.add_argument(
        "--mode",
        choices=tuple(MODE_RULES),
        default="general",
        help="Specialized prompt type",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help="Expected duration in seconds; defaults to 30 for non-extension timelines",
    )
    parser.add_argument(
        "--entry",
        choices=("generic", "volc-api"),
        default="generic",
        help="Entry contract; volc-api keeps request parameters outside the prompt",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return a failure exit code when warnings are present",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        text = read_text(args.prompt)
    except (OSError, UnicodeError) as exc:
        print(f"无法读取提示词：{exc}", file=sys.stderr)
        return 2

    failures: list[str] = []
    warnings: list[str] = []
    passes: list[str] = []
    prompt_body = text.strip()
    character_count = len(prompt_body)

    if not prompt_body:
        failures.append("提示词为空")
    if character_count > MAX_PROMPT_CHARS:
        failures.append(
            f"提示词超过字符上限：{character_count} > {MAX_PROMPT_CHARS}"
        )
    else:
        passes.append(
            f"提示词字符数符合上限：{character_count}/{MAX_PROMPT_CHARS}"
        )
    if character_count < 80:
        warnings.append("提示词过短，可能缺少生产字段")

    for pattern in PLACEHOLDER_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            failures.append(f"存在未替换占位符：{match.group(0)}")
            break

    common_rules = dict(COMMON_RULES)
    if args.entry == "volc-api":
        common_rules.pop("画幅", None)
        if re.search(
            r"(?:resolution|output_format|generate_audio|watermark|"
            r"(?:480|720|1080)p|(?:ratio|duration)\s*[=:])",
            text,
            flags=re.IGNORECASE,
        ):
            warnings.append("火山方舟 API 请求参数疑似混入纯净 Prompt")
    add_missing_rules(text, common_rules, warnings)
    add_missing_rules(text, MODE_RULES[args.mode], warnings)
    timeline = audit_timeline(text, args.duration, failures, warnings)
    audit_references(text, failures, warnings)
    audit_conflicts(text, failures, warnings)
    audit_dialogue(text, args.mode, warnings)
    audit_third_person(text, warnings)
    audit_optics(text, args.mode, failures, warnings)
    audit_generation_groups(text, warnings)

    if timeline:
        passes.append(f"识别到{len(timeline)}个连续时间段")
    if not failures:
        passes.append("未发现硬冲突")
    if not warnings:
        passes.append("必需结构字段齐全")

    result = {
        "mode": args.mode,
        "entry": args.entry,
        "failures": failures,
        "warnings": warnings,
        "passes": passes,
        "summary": {
            "character_count": character_count,
            "max_characters": MAX_PROMPT_CHARS,
            "failure_count": len(failures),
            "warning_count": len(warnings),
            "pass_count": len(passes),
        },
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for item in failures:
            print(f"[FAIL] {item}")
        for item in warnings:
            print(f"[WARN] {item}")
        for item in passes:
            print(f"[PASS] {item}")
        print(
            "SUMMARY "
            f"failures={len(failures)} warnings={len(warnings)} passes={len(passes)}"
        )

    if failures or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
