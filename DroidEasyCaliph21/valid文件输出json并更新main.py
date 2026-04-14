#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
功能：根据 apis 字典自动生成影视站点配置文件（支持 JSON/XML 格式）

输入格式：
    从 api_xml_json_test2_result_valid.json 文件读取 apis 数据
    文件格式：{"🔅站点名称ᴴ": "https://xxx.com/api/xml.html", ...}

功能说明：
    1. 从 JSON 文件读取 apis 数据，自动提取 API URL 和站点名称
    2. name 字段原样保留（含图标符号）
    3. id 和文件名使用中文拼音自动生成（保留英文数字，去除特殊符号）
    4. 实时请求 API 获取最新数据（自动识别 JSON 或 XML 格式）
    5. classEntities 动态生成（list 中出现过的分类优先）
    6. dtNodesEntities 从 vod_play_from 字段动态提取，name 命名为线路一、线路二...
    7. favicon 自动检测，不存在则留空
    8. description 直接使用站点名称
    9. 支持多站点批量处理
    10. 配置文件保存到 ./plugins/json/ 目录
    11. 自动清洗 URL：去除 /at/ 及其后面的字符
    12. 支持 XML 格式响应（/xml.html, .xml.php 等）
    13. 已存在的配置文件自动跳过，避免重复处理
    14. 无数据时自动跳过，不保存空配置
    15. 自动更新 ./zym.index.main.json 的 list 数组（每次运行清空重建）

输出：
    ./plugins/json/{拼音}.json
    ./zym.index.main.json (更新 list)
"""

import json
import os
import requests
import xml.etree.ElementTree as ET
from urllib.parse import urlparse
from pypinyin import lazy_pinyin


def chinese_to_pinyin(text):
    """
    将文本转换为拼音（用于 id 和文件名）
    规则：中文转拼音，英文/数字保留原样，其他符号去除
    例如：🔅非凡影视ᴴ -> feifanyingshi
          🔅OK资源ᴴ -> okziyuan
          🔅360资源网ᴴ -> 360ziyuanwang
    """
    result = []
    for char in text:
        if '\u4e00' <= char <= '\u9fff':
            # 中文字符转拼音
            result.extend(lazy_pinyin(char))
        elif 'a' <= char <= 'z' or 'A' <= char <= 'Z' or '0' <= char <= '9':
            # 标准英文字母和数字保留原样（转小写）
            result.append(char.lower())
        # 其他字符（图标、ᴴ、🔅、特殊符号等）忽略
    
    return ''.join(result)


def clean_api_url(url):
    """清洗 API URL，如果包含 /at/，则去除 /at/ 及其后面的所有字符"""
    if '/at/' in url:
        cleaned_url = url.split('/at/')[0]
        print(f"   🔧 URL 已清洗: {url} -> {cleaned_url}")
        return cleaned_url
    return url


def check_favicon_exists(favicon_url, timeout=3):
    """检查 favicon 是否存在，不存在则返回空字符串"""
    try:
        resp = requests.head(favicon_url, timeout=timeout)
        if resp.status_code == 200:
            return favicon_url
    except:
        pass
    return ""


def parse_xml_api(xml_text):
    """
    解析 XML 格式的 API 响应，提取 list 和 class 数据
    返回格式与 JSON API 保持一致
    """
    # 清理文本：去除 BOM 头、前后空白
    if xml_text.startswith('\ufeff'):
        xml_text = xml_text[1:]
    xml_text = xml_text.strip()
    
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as e:
        # 打印前200字符帮助调试
        print(f"   XML 解析失败，内容预览: {xml_text[:200]}")
        raise Exception(f"XML 解析失败: {e}")
    
    # 提取 class 信息
    class_list = []
    class_elem = root.find('class')
    if class_elem is not None:
        for ty in class_elem.findall('ty'):
            type_id = ty.get('id')
            type_name = ty.text
            if type_id and type_name:
                class_list.append({
                    "type_id": int(type_id),
                    "type_name": type_name
                })
    
    # 提取 list 信息
    video_list = []
    list_elem = root.find('list')
    if list_elem is not None:
        for video in list_elem.findall('video'):
            id_elem = video.find('id')
            tid_elem = video.find('tid')
            name_elem = video.find('name')
            type_elem = video.find('type')
            dt_elem = video.find('dt')
            last_elem = video.find('last')
            
            vod_id = int(id_elem.text) if id_elem is not None and id_elem.text else 0
            type_id = int(tid_elem.text) if tid_elem is not None and tid_elem.text else 0
            vod_name = name_elem.text.strip() if name_elem is not None and name_elem.text else ""
            type_name = type_elem.text if type_elem is not None and type_elem.text else ""
            vod_play_from = dt_elem.text if dt_elem is not None and dt_elem.text else ""
            vod_time = last_elem.text if last_elem is not None and last_elem.text else ""
            
            if vod_id > 0:
                video_list.append({
                    "vod_id": vod_id,
                    "vod_name": vod_name,
                    "type_id": type_id,
                    "type_name": type_name,
                    "vod_time": vod_time,
                    "vod_play_from": vod_play_from
                })
    
    # 获取分页信息
    page = 1
    pagecount = 1
    total = len(video_list)
    limit = len(video_list)
    if list_elem is not None:
        page = int(list_elem.get('page', 1))
        pagecount = int(list_elem.get('pagecount', 1))
        total = int(list_elem.get('recordcount', len(video_list)))
        limit = int(list_elem.get('pagesize', len(video_list)))
    
    return {
        "pagecount": pagecount,
        "total": total,
        "page": page,
        "limit": limit,
        "list": video_list,
        "class": class_list
    }


def fetch_api_data(url, headers, timeout=10):
    """请求 API 并自动解析 JSON 或 XML 格式的响应"""
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    
    content_type = resp.headers.get('Content-Type', '').lower()
    text = resp.text.strip()
    
    # 检查是否返回了 HTML 错误页面
    if text.startswith('<!DOCTYPE') or text.startswith('<html'):
        raise Exception("返回的是 HTML 页面，不是有效数据")
    
    # 尝试解析 JSON
    if text.startswith('{') or text.startswith('[') or 'json' in content_type:
        try:
            data = resp.json()
            if 'list' not in data:
                data['list'] = []
            if 'class' not in data:
                data['class'] = []
            return data
        except:
            pass
    
    # 尝试解析 XML
    if text.startswith('<') or 'xml' in content_type:
        return parse_xml_api(text)
    
    raise Exception("无法识别的响应格式（既不是 JSON 也不是 XML）")


def load_apis_from_file(filepath):
    """从 JSON 文件读取 apis 数据"""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            apis = json.load(f)
        print(f"✅ 成功读取配置文件: {filepath}")
        print(f"   共找到 {len(apis)} 个站点")
        return apis
    except FileNotFoundError:
        print(f"❌ 文件不存在: {filepath}")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ JSON 解析失败: {e}")
        return None


def load_main_json(filepath="./zym.index.main.json"):
    """加载主配置文件"""
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    
    # 默认结构
    return {
        "name": "DroidEasyCaliph21",
        "icon": "/zym.index.main.png",
        "description": "插件仓库订阅测试，此订阅仅供学习使用，请勿分享和传播。",
        "list": []
    }


def save_main_json(data, filepath="./zym.index.main.json"):
    """保存主配置文件"""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def update_main_json(all_configs, filepath="./zym.index.main.json"):
    """
    更新主配置文件的 list 数组
    先清空，再重新添加所有成功生成的配置
    all_configs: list of dict, 每个包含 id, name, favicon_url
    """
    main_data = load_main_json(filepath)
    
    # 清空 list
    main_data["list"] = []
    
    # 重新添加所有配置
    for config_info in all_configs:
        new_entry = {
            "id": config_info["id"],
            "icon": config_info["favicon_url"] or "",
            "name": config_info["name"],
            "versionCode": 1,
            "versionName": "1.0.0",
            "description": config_info["name"],
            "updateDescription": "",
            "isSupportClass": True,
            "isSupportSearch": True,
            "isSupportHomeRecommends": False,
            "autoInstallAtFirstLaunch": True,
            "downloadUrl": f"/plugins/json/{config_info['id']}.json",
            "engineType": "Mac"
        }
        main_data["list"].append(new_entry)
    
    save_main_json(main_data, filepath)
    print(f"\n📝 已更新主配置文件: {filepath}，共 {len(all_configs)} 个站点")


def generate_config(apis_input, output_dir="./plugins/json", skip_existing=True, main_json_path="./zym.index.main.json"):
    """根据输入的 apis 字典生成配置文件，支持多值"""
    if not apis_input:
        raise ValueError("apis 输入为空")

    os.makedirs(output_dir, exist_ok=True)

    results = []
    success_configs = []  # 收集成功生成的配置
    success_count = 0
    fail_count = 0
    skip_count = 0

    for original_name, api_url in apis_input.items():
        print(f"\n📡 正在处理: {original_name}")

        # 生成拼音（用于 id 和文件名）
        pinyin_name = chinese_to_pinyin(original_name)
        config_id = pinyin_name
        filename = f"{pinyin_name}.json"
        filepath = os.path.join(output_dir, filename)

        # 检查文件是否已存在
        if skip_existing and os.path.exists(filepath):
            print(f"   ⏭️ 文件已存在，跳过: {filepath}")
            skip_count += 1
            # 即使文件已存在，也要收集配置信息用于更新主配置
            parsed_url = urlparse(api_url)
            domain = f"{parsed_url.scheme}://{parsed_url.netloc}"
            favicon_url = check_favicon_exists(f"{domain}/favicon.ico")
            success_configs.append({
                "id": config_id,
                "name": original_name,
                "favicon_url": favicon_url
            })
            continue

        # 清洗 URL
        clean_url = clean_api_url(api_url)

        # 解析域名并检查 favicon
        parsed_url = urlparse(clean_url)
        domain = f"{parsed_url.scheme}://{parsed_url.netloc}"
        favicon_url = check_favicon_exists(f"{domain}/favicon.ico")

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        try:
            api_data = fetch_api_data(clean_url, headers, timeout=10)
        except Exception as e:
            print(f"   ❌ API 请求失败: {e}")
            fail_count += 1
            continue

        # 安全获取 list 和 class
        api_list = api_data.get("list") or []
        api_class = api_data.get("class") or []

        # 检查是否有有效数据
        if not api_list:
            print(f"   ⚠️ 没有获取到任何影片数据，跳过保存")
            fail_count += 1
            continue

        if not api_class:
            print(f"   ⚠️ 没有获取到分类数据，跳过保存")
            fail_count += 1
            continue

        # 动态获取 dtNodesEntities（从 list 中的 vod_play_from 提取）
        play_sources = {}
        line_number = 1
        for item in api_list:
            play_from = item.get("vod_play_from", "")
            for source_id in play_from.split(","):
                source_id = source_id.strip()
                if source_id and source_id not in play_sources:
                    play_sources[source_id] = {
                        "id": source_id,
                        "name": f"线路{line_number}",
                        "weight": line_number - 1,
                        "videoType": "Direct" if "m3u8" in source_id.lower() else "Sniff",
                        "canDownload": "m3u8" in source_id.lower()
                    }
                    line_number += 1

        dt_nodes = list(play_sources.values())
        if not dt_nodes:
            dt_nodes = [
                {"id": "tpm3u8", "name": "线路一", "weight": 0, "videoType": "Direct", "canDownload": True},
                {"id": "tpiframe", "name": "线路二", "weight": 1, "videoType": "Sniff", "canDownload": False}
            ]

        # 构建 classEntities（list 中出现过的分类优先）
        seen_order = []
        for item in api_list:
            type_id = str(item.get("type_id", ""))
            type_name = item.get("type_name", "")
            title = type_name.split("/")[-1] if "/" in type_name else type_name
            if type_id and type_id not in [c["url"] for c in seen_order]:
                seen_order.append({"url": type_id, "title": title})

        all_classes = {}
        for cls in api_class:
            type_id = str(cls.get("type_id", ""))
            type_name = cls.get("type_name", "")
            title = type_name.split("/")[-1] if "/" in type_name else type_name
            if type_id:
                all_classes[type_id] = title

        class_entities = []
        weight = 1
        for c in seen_order:
            class_entities.append({"url": c["url"], "title": c["title"], "weight": weight})
            weight += 1
        for type_id, title in all_classes.items():
            if type_id not in [c["url"] for c in seen_order]:
                class_entities.append({"url": type_id, "title": title, "weight": weight})
                weight += 1

        # 生成配置
        config = {
            "id": config_id,
            "api": clean_url,
            "name": original_name,
            "weight": 0,
            "versionCode": 1,
            "versionName": "1.0.0",
            "favicon": favicon_url,
            "description": original_name,
            "supportClass": True,
            "supportSearch": True,
            "headers": headers,
            "dtNodesEntities": dt_nodes,
            "classEntities": class_entities
        }

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)

        print(f"   ✅ 已生成: {filepath}")
        print(f"      id = {config_id}")
        print(f"      favicon = {favicon_url or '(不存在)'}")
        print(f"      线路数 = {len(dt_nodes)}")
        
        # 收集成功生成的配置信息
        success_configs.append({
            "id": config_id,
            "name": original_name,
            "favicon_url": favicon_url
        })
        
        success_count += 1

        results.append({
            "name": original_name,
            "filepath": filepath,
            "config": config
        })

    # 所有处理完成后，统一更新主配置文件
    if success_configs:
        update_main_json(success_configs, main_json_path)
    else:
        print(f"\n⚠️ 没有成功生成的配置，跳过更新主配置文件")

    print(f"\n🎉 处理完成！成功: {success_count}, 失败: {fail_count}, 跳过: {skip_count}, 总计: {len(apis_input)}")
    return results


if __name__ == "__main__":
    input_file = "api_xml_json_test2_result_valid.json"
    
    apis = load_apis_from_file(input_file)
    
    if apis:
        generate_config(apis, output_dir="./plugins/json", skip_existing=True, main_json_path="./zym.index.main.json")
    else:
        print("❌ 无法读取 apis 数据，程序退出")