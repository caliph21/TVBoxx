import requests
import json
import time
import concurrent.futures
from urllib.parse import urlparse
import os
import urllib3
import warnings
from datetime import datetime
import uuid

# 禁用SSL警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
warnings.filterwarnings('ignore', category=urllib3.exceptions.InsecureRequestWarning)

# self.maya字典内容
self_maya = {
    "🔅非凡影视ᴴ": "http://ffzy5.tv/api.php/provide/vod",
    "🔅如意资源ᴴ": "http://cj.rycjapi.com/api.php/provide/vod",
    "🔅飞速资源ᴴ": "http://fszy1.com/api.php/provide/vod",
    "🔅映迷ᴴ": "https://www.inmi.app/api.php/provide/vod",
    "🔅ok资源ᴴ": "https://api.okzy.org/api.php/provide/vod",
    "🔅豪华资源网ᴴ": "https://hhzyapi.com/api.php/provide/vod/at/xml",
    "🔅TV酷影视ᴴ": "https://www.tvkuys.xyz/api.php/app",
    "🔅快车资源网ᴴ": "https://caiji.kczyapi.com/api.php/provide/vod/at/xml",
    "🔅云解资源网ᴴ": "https://m3u8.apiyhzy.com/api.php/provide/vod/at/xml",
    "🔅无尽ᴴ": "https://api.wujinapi.net/api.php/provide/vod",
    "🔅红牛ᴴ": "https://hongniuzy2.com/api.php/provide/vod",
    "🔅樱花资源ᴴ": "https://yhzy.cc/api.php/provide/vod/at/xml",
    "🔅红牛资源网ᴴ": "https://www.hongniuzy3.com/api.php/provide/vod/at/xml",
    "🔅量子资源网ᴴ": "https://cj.lziapi.com/api.php/provide/vod/at/xml",
    "🔅速播资源网ᴴ": "https://subocaiji.com/api.php/provide/vod/at/xml",
    "🔅滴滴资源ᴴ": "https://api.ddapi.cc/api.php/provide/vod",
    "🔅魔都动漫ᴴ": "https://caiji.moduapi.cc/api.php/provide/vod/at/xml",
    "🔅极速资源网ᴴ": "https://jszyapi.com/api.php/provide/vod/at/xml",
    "🔅无尽资源ᴴ": "https://api.wujinapi.com/api.php/provide/vod",
    "🔅金鹰资源网ᴴ": "https://jyzyapi.com/provide/vod/at/xmlsea",
    "🔅KK资源ᴴ": "https://kkzy.me/api.php/provide/vod",
    "🔅虎牙资源网ᴴ": "https://www.huyaapi.com/api.php/provide/vod/at/xml",
    "🔅飘零影院ᴴ": "https://p2100.net/api.php/provide/vod/at/xml",
    "🔅新浪资源网ᴴ": "https://api.xinlangapi.com/xinlangapi.php/provide/vod/at/xml",
    "🔅77韩剧ᴴ": "https://www.77hanju.com/api.php/provide/vod",
    "🔅四二ᴴ": "https://42.la/api.php/provide/vod",
    "🔅电影天堂资源ᴴ": "http://caiji.dyttzyapi.com/api.php/provide/vod/at/xml",
    "🔅豆瓣资源ᴴ": "https://dbzy.tv/api.php/provide/vod/at/xml",
    "🔅最大ᴴ": "https://zuidazy.me/api.php/provide/vod",
    "🔅最大资源网ᴴ": "https://api.zuidapi.com/api.php/provide/vod/at/xml",
    "🔅无尽资源网ᴴ": "https://api.wujinapi.me/api.php/provide/vod/at/xml",
    "🔅索尼资源网ᴴ": "https://suoniapi.com/api.php/provide/vod/from/snm3u8/at/xml",
    "🔅汪汪短剧ᴴ": "https://wwzy.tv/api.php/provide/vod/at/xml",
    "🔅牛牛资源ᴴ": "https://api.niuniuzy.me/api.php/provide/vod/from/nnm3u8/at/xml",
    "🔅步步高ᴴ": "https://api.yparse.com/api/json",
    "🔅茅台资源ᴴ": "https://caiji.maotaizy.cc/api.php/provide/vod/at/xml",
    "🔅魔都资源ᴴ": "https://www.mdzyapi.com/api.php/provide/vod",
    "🔅360资源网ᴴ": "https://360zy.com/api.php/provide/vod/at/xml",
    "🔅红牛资源2ᴴ": "https://www.hongniuzy2.com/api.php/provide/vod",
  "🔅iKun资源ᴴ": "https://ikunzyapi.com/api.php/provide/vod",
  "🔅爱短剧.ccᴴ": "https://www.aiduanju.cc",
  "🔅无尽ᴴ": "https://api.wujinapi.cc/api.php/provide/vod",
   "🔅金鹰点播ᴴ": "https://jinyingzy.com/api.php/provide/vod",
  "🔅优质资源库1080ᴴ": "https://api.yzzy-api.com/inc/ldg_api_all.php/provide/vod",
   "🔅U酷资源88ᴴ": "https://api.ukuapi88.com/api.php/provide/vod",
    "🔅旺旺资源ᴴ": "https://api.wwzy.tv/api.php/provide/vod",
}

def get_current_time():
    """获取当前时间的ISO格式字符串（带时区）"""
    now = datetime.now()
    # 格式化为ISO 8601格式，包含时区
    return now.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "+08:00"

def normalize_url(url):
    """规范化URL，去除尾部斜杠、空格和/at/xml"""
    if not url:
        return ""
    
    url = url.strip()
    
    # 确保有协议前缀
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url
    
    # 去除尾部斜杠
    url = url.rstrip('/')
    
    # 删除末尾的/at/xml（不区分大小写）
    # 检查是否以/at/xml结尾，如果有则删除
    url_lower = url.lower()
    if url_lower.endswith('/at/xml'):
        # 删除末尾的/at/xml（保持原始大小写）
        url = url[:-7]  # '/at/xml' 共7个字符
    
    # 再次去除可能因删除/at/xml而产生的尾部斜杠
    url = url.rstrip('/')
    
    return url

def get_host_from_url(url):
    """从URL中提取host（域名）"""
    try:
        parsed = urlparse(url)
        return parsed.netloc.lower()
    except:
        return ""

def convert_name_to_maya_format(name):
    """将名称转换为🔅...ᴴ格式"""
    if not name:
        return "🔅未命名资源ᴴ"
    
    # 去除首尾空格
    name = name.strip()
    
    # 如果已经是🔅开头和ᴴ结尾，直接返回
    if name.startswith('🔅') and name.endswith('ᴴ'):
        return name
    
    # 如果以🔅开头但没有ᴴ结尾，添加ᴴ
    if name.startswith('🔅') and not name.endswith('ᴴ'):
        return name + 'ᴴ'
    
    # 如果以ᴴ结尾但没有🔅开头，添加🔅
    if name.endswith('ᴴ') and not name.startswith('🔅'):
        return '🔅' + name
    
    # 既没有🔅也没有ᴴ，都添加
    return '🔅' + name + 'ᴴ'

def convert_maya_to_api_list(maya_dict):
    """将self.maya字典转换为API列表格式，保持原始名称格式"""
    api_list = []
    
    for original_name, url in maya_dict.items():
        url = normalize_url(url)
        if not url:
            continue
        
        # 生成key（使用host）
        host = get_host_from_url(url)
        if host:
            # 使用host生成key，替换特殊字符
            key = host.replace('.', '_').replace('-', '_')
        else:
            # 如果无法获取host，使用名称生成key（去除特殊字符）
            key_name = ''.join([c for c in original_name if c.isalnum() or c in (' ', '_', '-')])
            key = key_name.lower().replace(' ', '_')[:30]
        
        api_list.append({
            'key': key,
            'name': original_name,  # 使用原始名称，保持格式如"🔅如意资源ᴴ"
            'api': url,
            'active': True,
            'host': host
        })
    
    return api_list

def test_api(api_info):
    """测试单个API的连通性"""
    url = api_info['api']
    name = api_info['name']
    
    try:
        start_time = time.time()
        
        # 从URL中提取域名作为Referer
        parsed = urlparse(url)
        referer = f"{parsed.scheme}://{parsed.netloc}/" if parsed.netloc else "https://hhzyapi.com/"
        
        # 使用GET方法测试
        resp = requests.get(
            url, 
            timeout=10,
            verify=False,
            allow_redirects=True,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/json, text/html, */*',
                'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Referer': referer,
                'Cache-Control': 'no-cache',
                'Pragma': 'no-cache',
                'Sec-Fetch-Dest': 'empty',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Site': 'same-origin',
            },
            stream=True
        )
        resp.close()
        
        response_time = int((time.time() - start_time) * 1000)
        
        status_code = resp.status_code
        if 200 <= status_code < 300:
            return api_info, response_time, True, status_code
        else:
            return api_info, response_time, False, status_code
            
    except requests.exceptions.SSLError:
        return api_info, 0, False, "SSL Error"
    except requests.exceptions.ConnectionError:
        return api_info, 0, False, "Connection Failed"
    except requests.exceptions.Timeout:
        return api_info, 0, False, "Request Timeout"
    except Exception as e:
        return api_info, 0, False, f"Error: {str(e)[:30]}"

def test_all_apis(api_list, max_workers=20):
    """测试所有API的连通性"""
    results = []
    successful = []
    failed = []
    
    print(f"开始测试 {len(api_list)} 个API的连通性...")
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_api = {executor.submit(test_api, api): api for api in api_list}
        
        completed = 0
        total = len(api_list)
        
        for future in concurrent.futures.as_completed(future_to_api):
            completed += 1
            if completed % 10 == 0 or completed == total:
                print(f"测试进度: {completed}/{total} ({completed/total*100:.1f}%)")
            
            api_info, response_time, success, status = future.result()
            
            result = {
                'api_info': api_info,
                'response_time': response_time,
                'success': success,
                'status': status
            }
            results.append(result)
            
            if success:
                successful.append(result)
            else:
                failed.append(result)
    
    # 按响应时间排序（从快到慢）
    successful_sorted = sorted(successful, key=lambda x: x['response_time'])
    
    print(f"\n测试完成!")
    print(f"成功: {len(successful)} 个")
    print(f"失败: {len(failed)} 个")
    
    return successful_sorted, failed

def update_db_json(db_file_path, self_maya):
    """更新db.json文件 - 优先使用self.maya的数据"""
    
    print(f"\n{'='*60}")
    print(f"开始更新 {db_file_path}")
    print(f"{'='*60}")
    
    # 1. 读取原始db.json文件
    print(f"读取原始文件: {db_file_path}")
    try:
        with open(db_file_path, 'r', encoding='utf-8') as f:
            db_data = json.load(f)
    except Exception as e:
        print(f"读取文件失败: {e}")
        return 0, 0, []
    
    original_apis = db_data.get('sites', [])
    print(f"原始API数量: {len(original_apis)}")
    
    # 2. 转换self.maya为API列表格式（保持原始名称格式）
    maya_apis = convert_maya_to_api_list(self_maya)
    print(f"self.maya中的API数量: {len(maya_apis)}")
    
    # 3. 构建host到API的映射
    host_to_api = {}
    successful_non_maya_apis = []  # 记录成功的且不在self.maya中的API
    
    # 获取self.maya的所有host
    maya_hosts = set()
    for api in maya_apis:
        host = api.get('host')
        if host:
            maya_hosts.add(host)
    
    # 首先，添加所有self.maya中的API（优先级高）
    for api in maya_apis:
        host = api.get('host')
        if host:
            # 复制API信息，移除host字段（保持原始格式）
            api_info = {k: v for k, v in api.items() if k != 'host'}
            host_to_api[host] = api_info
            print(f"添加maya API: {host} -> {api['name']}")
    
    # 然后，添加db.json中不在self.maya中的API
    for api in original_apis:
        api_url = normalize_url(api.get('api', ''))
        host = get_host_from_url(api_url)
        if host:
            # 如果这个host已经在self.maya中存在，跳过（优先使用self.maya的数据）
            if host in host_to_api:
                print(f"跳过db.json中的重复API: {host} (已存在maya版本)")
                continue
            
            # 添加db.json中的API
            api_info = api.copy()
            api_info['api'] = api_url  # 确保URL规范化
            # 转换名称为maya格式
            api_info['name'] = convert_name_to_maya_format(api_info.get('name', '未命名资源'))
            host_to_api[host] = api_info
            print(f"添加db.json API: {host} -> {api_info['name']}")
        else:
            print(f"警告: 无法从URL获取host: {api_url[:50]}...")
    
    # 4. 转换为列表
    all_apis = list(host_to_api.values())
    print(f"\n合并后API总数: {len(all_apis)}")
    print(f"来自maya: {len(maya_apis)}")
    print(f"来自db.json且不重复: {len(all_apis) - len(maya_apis)}")
    
    # 5. 测试所有API的连通性
    # 为测试添加host字段
    for api in all_apis:
        api['host'] = get_host_from_url(api.get('api', ''))
    
    successful, failed = test_all_apis(all_apis)
    
    # 6. 收集成功的且不在self.maya中的API
    for result in successful:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host not in maya_hosts:
            successful_non_maya_apis.append({
                'name': api_info['name'],
                'api': api_info['api'],
                'host': host
            })
    
    # 7. 准备最终API列表（成功的按速度排序，失败的放在最后）
    final_apis = []
    
    # 添加成功的API（按响应时间排序）
    for result in successful:
        api_info = result['api_info']
        # 移除host字段，保持原始格式
        if 'host' in api_info:
            del api_info['host']
        final_apis.append(api_info)
    
    # 添加失败的API
    for result in failed:
        api_info = result['api_info']
        api_info['active'] = False  # 将失败的标记为不活跃
        if 'host' in api_info:
            del api_info['host']
        final_apis.append(api_info)
    
    # 8. 更新db_data
    db_data['sites'] = final_apis
    
    # 9. 备份原始文件
    backup_path = db_file_path + '.bak'
    try:
        with open(backup_path, 'w', encoding='utf-8') as f:
            json.dump({'sites': original_apis}, f, ensure_ascii=False, indent=2)
        print(f"\n原始文件已备份到: {backup_path}")
    except Exception as e:
        print(f"警告: 无法创建备份文件: {e}")
    
    # 10. 保存更新后的文件
    try:
        with open(db_file_path, 'w', encoding='utf-8') as f:
            json.dump(db_data, f, ensure_ascii=False, indent=2)
        print(f"更新后的文件已保存到: {db_file_path}")
    except Exception as e:
        print(f"保存文件失败: {e}")
        return 0, 0, []
    
    # 11. 显示统计信息
    print(f"\n{'='*60}")
    print("db.json更新完成!")
    print(f"{'='*60}")
    print(f"原始API数量: {len(original_apis)}")
    print(f"更新后的API总数: {len(final_apis)}")
    print(f"成功可用的API: {len(successful)} 个")
    print(f"失败的API: {len(failed)} 个")
    print(f"来自maya的API: {len(maya_apis)} 个")
    print(f"成功且不在maya中的API: {len(successful_non_maya_apis)} 个")
    
    # 显示最快的10个API
    if successful:
        print(f"\n最快的10个API:")
        print(f"{'序号':<4} {'响应时间':<10} {'名称':<25} {'URL'}")
        print(f"{'-'*60}")
        for i, result in enumerate(successful[:10], 1):
            api_info = result['api_info']
            name = api_info.get('name', '未命名')
            url = api_info.get('api', '无URL')
            print(f"{i:<4} {result['response_time']:<10}ms {name[:25]:<25} {url[:40]}...")
    
    # 显示被替换的API信息
    print(f"\n数据源统计:")
    print(f"- self.maya中的API: {len(maya_apis)} 个")
    print(f"- db.json中的独有API: {len(all_apis) - len(maya_apis)} 个")
    print(f"- 被替换的重复API: {len(original_apis) - (len(all_apis) - len(maya_apis))} 个")
    
    return len(successful), len(failed), successful_non_maya_apis

def create_unified_site_entry(host, maya_api=None, original_site=None, is_active=1):
    """创建统一格式的site条目"""
    current_time = get_current_time()
    
    # 如果是从maya来的数据，优先使用maya的数据
    if maya_api:
        return {
            'id': str(uuid.uuid4()) if not original_site else original_site.get('id', str(uuid.uuid4())),
            'key': maya_api.get('key', ''),
            'name': maya_api.get('name', '未命名'),
            'api': maya_api.get('api', ''),
            'type': 2,
            'isActive': is_active,
            'time': current_time,
            'isDefault': 0,
            'remark': "",
            'tags': ["优秀"],
            'priority': 1,
            'proxyMode': "none",
            'customProxy': ""
        }
    # 如果是保留的原始site数据
    elif original_site:
        # 转换名称为maya格式
        name = convert_name_to_maya_format(original_site.get('name', '未命名资源'))
        
        return {
            'id': original_site.get('id', str(uuid.uuid4())),
            'key': original_site.get('key', ''),
            'name': name,
            'api': normalize_url(original_site.get('api', '')),
            'type': 2,
            'isActive': is_active,
            'time': current_time,
            'isDefault': 0,
            'remark': "",
            'tags': ["优秀"],
            'priority': 1,
            'proxyMode': "none",
            'customProxy': ""
        }
    # 其他情况
    else:
        return {
            'id': str(uuid.uuid4()),
            'key': host.replace('.', '_').replace('-', '_'),
            'name': '🔅未命名资源ᴴ',
            'api': '',
            'type': 2,
            'isActive': is_active,
            'time': current_time,
            'isDefault': 0,
            'remark': "",
            'tags': ["优秀"],
            'priority': 1,
            'proxyMode': "none",
            'customProxy': ""
        }

def update_omibox_json(omibox_file_path, self_maya):
    """更新omibox.json文件 - 优先使用self.maya的数据，与db.json规则相同"""
    
    print(f"\n{'='*60}")
    print(f"开始更新 {omibox_file_path}")
    print(f"{'='*60}")
    
    # 1. 读取原始omibox.json文件
    print(f"读取原始文件: {omibox_file_path}")
    try:
        with open(omibox_file_path, 'r', encoding='utf-8') as f:
            omibox_data = json.load(f)
    except Exception as e:
        print(f"读取文件失败: {e}")
        return 0, 0, []
    
    original_sites = omibox_data.get('sites', [])
    print(f"原始API数量: {len(original_sites)}")
    
    # 2. 转换self.maya为API列表格式（保持原始名称格式）
    maya_apis = convert_maya_to_api_list(self_maya)
    print(f"self.maya中的API数量: {len(maya_apis)}")
    
    # 3. 构建host到site的映射
    host_to_site = {}
    host_to_maya = {}
    host_to_original = {}
    successful_non_maya_apis = []  # 记录成功的且不在self.maya中的API
    
    # 构建maya的host映射
    for api in maya_apis:
        host = api.get('host')
        if host:
            host_to_maya[host] = api
    
    # 获取self.maya的所有host
    maya_hosts = set(host_to_maya.keys())
    
    # 构建原始site的host映射
    for site in original_sites:
        api_url = normalize_url(site.get('api', ''))
        host = get_host_from_url(api_url)
        if host:
            host_to_original[host] = site
    
    # 4. 处理优先级：优先使用self.maya的数据
    all_hosts = set(list(host_to_maya.keys()) + list(host_to_original.keys()))
    
    # 用于测试的API列表
    test_apis = []
    
    # 首先处理self.maya中的API（高优先级）
    for host in all_hosts:
        if host in host_to_maya:
            # 优先使用self.maya的数据
            maya_api = host_to_maya[host]
            original_site = host_to_original.get(host)
            
            # 创建统一格式的site
            site = create_unified_site_entry(host, maya_api=maya_api, original_site=original_site, is_active=1)
            host_to_site[host] = site
            
            # 添加到测试列表
            test_apis.append({
                'key': site['key'],
                'name': site['name'],
                'api': site['api'],
                'active': True,
                'host': host
            })
            
            print(f"添加/更新maya API: {host} -> {site['name']}")
        elif host in host_to_original:
            # 只存在于原始site中的API
            original_site = host_to_original[host]
            
            # 创建统一格式的site
            site = create_unified_site_entry(host, original_site=original_site, is_active=1)
            host_to_site[host] = site
            
            # 添加到测试列表
            test_apis.append({
                'key': site['key'],
                'name': site['name'],
                'api': site['api'],
                'active': True,
                'host': host
            })
            
            print(f"添加原始API: {host} -> {site['name']}")
    
    # 5. 测试所有API的连通性
    successful, failed = test_all_apis(test_apis)
    
    # 6. 收集成功的且不在self.maya中的API
    for result in successful:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host not in maya_hosts:
            successful_non_maya_apis.append({
                'name': api_info['name'],
                'api': api_info['api'],
                'host': host
            })
    
    # 7. 根据测试结果更新isActive状态
    # 构建host到测试结果的映射
    host_test_result = {}
    for result in successful:
        api_info = result['api_info']
        host = api_info.get('host')
        if host:
            host_test_result[host] = (True, result['response_time'])
    
    for result in failed:
        api_info = result['api_info']
        host = api_info.get('host')
        if host:
            host_test_result[host] = (False, 0)
    
    # 8. 准备最终site列表（按响应时间排序）
    final_sites = []
    
    # 首先添加成功的sites（按响应时间排序）
    successful_results_sorted = sorted(successful, key=lambda x: x['response_time'])
    for result in successful_results_sorted:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host in host_to_site:
            site = host_to_site[host].copy()
            site['isActive'] = 1
            final_sites.append(site)
    
    # 然后添加失败的sites
    for result in failed:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host in host_to_site:
            site = host_to_site[host].copy()
            site['isActive'] = 0  # 将失败的标记为不活跃
            final_sites.append(site)
    
    # 9. 更新omibox_data
    omibox_data['sites'] = final_sites
    omibox_data['exportTime'] = get_current_time()
    omibox_data['total'] = len(final_sites)
    
    # 10. 备份原始文件
    backup_path = omibox_file_path + '.bak'
    try:
        with open(backup_path, 'w', encoding='utf-8') as f:
            json.dump({'sites': original_sites, 'exportTime': omibox_data.get('exportTime', ''), 'total': len(original_sites)}, f, ensure_ascii=False, indent=2)
        print(f"\n原始文件已备份到: {backup_path}")
    except Exception as e:
        print(f"警告: 无法创建备份文件: {e}")
    
    # 11. 保存更新后的文件
    try:
        with open(omibox_file_path, 'w', encoding='utf-8') as f:
            json.dump(omibox_data, f, ensure_ascii=False, indent=2)
        print(f"更新后的文件已保存到: {omibox_file_path}")
    except Exception as e:
        print(f"保存文件失败: {e}")
        return 0, 0, []
    
    # 12. 显示统计信息
    print(f"\n{'='*60}")
    print("omibox.json更新完成!")
    print(f"{'='*60}")
    print(f"原始API数量: {len(original_sites)}")
    print(f"更新后的API总数: {len(final_sites)}")
    print(f"成功可用的API: {len(successful)} 个")
    print(f"失败的API: {len(failed)} 个")
    print(f"来自maya的API: {len(maya_apis)} 个")
    print(f"成功且不在maya中的API: {len(successful_non_maya_apis)} 个")
    
    # 显示最快的10个API
    if successful:
        print(f"\n最快的10个API:")
        print(f"{'序号':<4} {'响应时间':<10} {'名称':<25} {'URL'}")
        print(f"{'-'*60}")
        for i, result in enumerate(successful_results_sorted[:10], 1):
            api_info = result['api_info']
            name = api_info.get('name', '未命名')
            url = api_info.get('api', '无URL')
            print(f"{i:<4} {result['response_time']:<10}ms {name[:25]:<25} {url[:40]}...")
    
    # 显示被替换的API信息
    print(f"\n数据源统计:")
    print(f"- self.maya中的API: {len(maya_apis)} 个")
    print(f"- omibox.json中的独有API: {len(all_hosts) - len(host_to_maya)} 个")
    print(f"- 被替换的重复API: {len(host_to_original) - (len(all_hosts) - len(host_to_maya))} 个")
    
    return len(successful), len(failed), successful_non_maya_apis



def generate_detail_from_api(api_url):
    """从API URL生成detail字段"""
    if not api_url:
        return ""
    
    try:
        parsed = urlparse(api_url)
        if parsed.netloc:
            # 使用与API相同的协议
            scheme = parsed.scheme if parsed.scheme else "https"
            return f"{scheme}://{parsed.netloc}"
    except:
        pass
    
    return ""

def convert_katelya_name(name, is_adult):
    """根据is_adult转换katelyaTV中的名称格式"""
    if not name:
        return "🔅未命名资源ᴴ" if not is_adult else "🔞未命名资源ᝰ"
    
    # 去除首尾空格
    name = name.strip()
    
    # 1. 先移除所有可能的前缀符号
    # 移除开头的特殊符号
    while name and (name.startswith('🔅') or name.startswith('🔞')):
        name = name[1:]
    
    # 移除结尾的特殊符号
    while name and (name.endswith('ᴴ') or name.endswith('ᝰ')):
        name = name[:-1]
    
    # 2. 处理TV前缀（包括TV-和单独的TV）
    # 处理TV-前缀
    if name.startswith('TV-'):
        name = name[3:]  # 移除"TV-"
    # 处理TV前缀（单独出现）
    elif name.startswith('TV'):
        # 检查"TV"后面是否有更多字符
        if len(name) > 2:
            # 判断后面字符的类型，决定如何处理
            next_char = name[2]
            # 如果下一个字符是数字、中文或其他非空格字符，移除"TV"
            if next_char.isdigit() or ('\u4e00' <= next_char <= '\u9fff') or next_char.isalpha():
                name = name[2:]  # 移除"TV"
    
    # 3. 处理AV前缀（包括AV-和单独的AV）
    # 处理AV-前缀
    if name.startswith('AV-'):
        name = name[3:]  # 移除"AV-"
    # 处理AV前缀（单独出现）
    elif name.startswith('AV'):
        # 检查"AV"后面是否有更多字符
        if len(name) > 2:
            # 判断后面字符的类型，决定如何处理
            next_char = name[2]
            # 如果下一个字符是数字、中文或其他非空格字符，移除"AV"
            if next_char.isdigit() or ('\u4e00' <= next_char <= '\u9fff') or next_char.isalpha():
                name = name[2:]  # 移除"AV"
    
    # 4. 再次检查是否还有TV-或AV-前缀（双重保险）
    if name.startswith('TV-'):
        name = name[3:]
    if name.startswith('AV-'):
        name = name[3:]
    
    # 5. 去除可能遗留的空格
    name = name.strip()
    
    # 6. 如果名称变为空，使用默认名称
    if not name:
        name = "未命名资源"
    
    # 7. 根据is_adult决定格式
    if is_adult:
        # AV资源：🔞...ᝰ
        return f'🔞{name}ᝰ'
    else:
        # TV资源：🔅...ᴴ
        return f'🔅{name}ᴴ'

def update_katelyaTV_json(katelyaTV_file_path, self_maya):
    """更新katelyaTV.json文件 - 与omibox.json相同的处理方式"""
    
    print(f"\n{'='*60}")
    print(f"开始更新 {katelyaTV_file_path}")
    print(f"{'='*60}")
    
    # 1. 读取原始katelyaTV.json文件
    print(f"读取原始文件: {katelyaTV_file_path}")
    try:
        with open(katelyaTV_file_path, 'r', encoding='utf-8') as f:
            katelyaTV_data = json.load(f)
    except Exception as e:
        print(f"读取文件失败: {e}")
        return 0, 0, []
    
    # 2. 提取api_site字典并转换为站点列表
    original_api_site = katelyaTV_data.get('api_site', {})
    print(f"原始API数量: {len(original_api_site)}")
    
    # 将api_site字典转换为站点列表格式
    original_sites = []
    for key, site_info in original_api_site.items():
        api_url = site_info.get('api', '')
        is_adult = site_info.get('is_adult', False)
        original_name = site_info.get('name', f'未命名_{key}')
        
        # 转换名称格式
        converted_name = convert_katelya_name(original_name, is_adult)
        
        # 生成detail字段（优先使用已有的，没有则从API生成）
        detail = site_info.get('detail', '')
        if not detail and api_url:
            detail = generate_detail_from_api(api_url)
        
        # 调试输出名称转换
        if "TV-" in original_name or "AV-" in original_name:
            print(f"名称转换: {original_name} -> {converted_name} (is_adult: {is_adult})")
        elif original_name.startswith('TV') and is_adult == False:
            print(f"名称转换: {original_name} -> {converted_name} (TV资源)")
        elif original_name.startswith('AV') and is_adult == True:
            print(f"名称转换: {original_name} -> {converted_name} (AV资源)")
        
        site_entry = {
            'id': key,  # 使用key作为id
            'key': key,
            'original_name': original_name,  # 保存原始名称用于调试
            'name': converted_name,
            'api': api_url,
            'is_adult': is_adult,
            'detail': detail
        }
        original_sites.append(site_entry)
    
    # 3. 转换self.maya为API列表格式（保持原始名称格式）
    maya_apis = convert_maya_to_api_list(self_maya)
    print(f"self.maya中的API数量: {len(maya_apis)}")
    
    # 4. 构建host到site的映射
    host_to_site = {}
    host_to_maya = {}
    host_to_original = {}
    successful_non_maya_apis = []  # 记录成功的且不在self.maya中的API
    
    # 构建maya的host映射
    for api in maya_apis:
        host = api.get('host')
        if host:
            host_to_maya[host] = api
    
    # 获取self.maya的所有host
    maya_hosts = set(host_to_maya.keys())
    
    # 构建原始site的host映射
    for site in original_sites:
        api_url = normalize_url(site.get('api', ''))
        host = get_host_from_url(api_url)
        if host:
            host_to_original[host] = site
    
    # 5. 处理优先级：优先使用self.maya的数据
    all_hosts = set(list(host_to_maya.keys()) + list(host_to_original.keys()))
    
    # 用于测试的API列表
    test_apis = []
    
    # 首先处理self.maya中的API（高优先级）
    for host in all_hosts:
        if host in host_to_maya:
            # 优先使用self.maya的数据
            maya_api = host_to_maya[host]
            
            # 检查原始site中是否有is_adult信息
            original_site = host_to_original.get(host)
            is_adult = original_site.get('is_adult', False) if original_site else False
            
            # 转换maya中的名称
            maya_name = maya_api.get('name', f'未命名_{host}')
            # 注意：maya中的名称已经是🔅...ᴴ格式，但如果是AV资源需要重新转换
            if is_adult:
                # 如果是AV资源，转换为🔞...ᝰ格式
                # 先提取原始名称（去掉🔅和ᴴ）
                clean_name = maya_name
                if clean_name.startswith('🔅'):
                    clean_name = clean_name[1:]
                if clean_name.endswith('ᴴ'):
                    clean_name = clean_name[:-1]
                converted_name = convert_katelya_name(clean_name, True)
            else:
                # 如果是TV资源，保持maya的格式或重新转换
                converted_name = convert_katelya_name(maya_name, False)
            
            site = {
                'id': str(uuid.uuid4()),
                'key': maya_api.get('key', host.replace('.', '_').replace('-', '_')),
                'name': converted_name,
                'api': normalize_url(maya_api.get('api', '')),
                'is_adult': is_adult,
                'detail': generate_detail_from_api(maya_api.get('api', ''))
            }
            
            host_to_site[host] = site
            
            # 添加到测试列表
            test_apis.append({
                'key': site['key'],
                'name': site['name'],
                'api': site['api'],
                'active': True,
                'host': host
            })
            
            print(f"添加/更新maya API: {host} -> {site['name']} (is_adult: {is_adult})")
        elif host in host_to_original:
            # 只存在于原始site中的API
            original_site = host_to_original[host]
            
            site = original_site.copy()
            
            # 确保URL规范化
            site['api'] = normalize_url(site.get('api', ''))
            
            # 确保有detail
            if not site.get('detail'):
                site['detail'] = generate_detail_from_api(site['api'])
            
            host_to_site[host] = site
            
            # 添加到测试列表
            test_apis.append({
                'key': site['key'],
                'name': site['name'],
                'api': site['api'],
                'active': True,
                'host': host
            })
            
            print(f"添加原始API: {host} -> {site['name']} (is_adult: {site.get('is_adult', False)})")
    
    # 6. 测试所有API的连通性
    successful, failed = test_all_apis(test_apis)
    
    # 7. 收集成功的且不在self.maya中的API
    for result in successful:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host not in maya_hosts:
            successful_non_maya_apis.append({
                'name': api_info['name'],
                'api': api_info['api'],
                'host': host
            })
    
    # 8. 根据测试结果更新api_site字典，按分类和响应时间排序
    new_api_site = {}
    
    # 将成功的API按分类分组
    tv_successful = []
    av_successful = []
    
    for result in successful:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host in host_to_site:
            site = host_to_site[host]
            # 根据is_adult分类
            if site.get('is_adult', False):
                av_successful.append((result, site))
            else:
                tv_successful.append((result, site))
    
    # 将失败的API按分类分组
    tv_failed = []
    av_failed = []
    
    for result in failed:
        api_info = result['api_info']
        host = api_info.get('host')
        if host and host in host_to_site:
            site = host_to_site[host]
            # 根据is_adult分类
            if site.get('is_adult', False):
                av_failed.append((result, site))
            else:
                tv_failed.append((result, site))
    
    # 排序：成功的TV按响应时间，成功的AV按响应时间
    tv_successful_sorted = sorted(tv_successful, key=lambda x: x[0]['response_time'])
    av_successful_sorted = sorted(av_successful, key=lambda x: x[0]['response_time'])
    
    # 失败的按名称排序
    tv_failed_sorted = sorted(tv_failed, key=lambda x: x[1]['name'])
    av_failed_sorted = sorted(av_failed, key=lambda x: x[1]['name'])
    
    # 按顺序添加：成功的TV -> 成功的AV -> 失败的TV -> 失败的AV
    all_sites_ordered = (tv_successful_sorted + av_successful_sorted + 
                        tv_failed_sorted + av_failed_sorted)
    
    for result, site in all_sites_ordered:
        # 生成新的key（使用原始site的key或基于host生成）
        host = get_host_from_url(site['api'])
        if host and host in host_to_original:
            original_key = host_to_original[host].get('key', '')
        else:
            original_key = site.get('key', '').replace('.', '_').replace('-', '_')
        
        if not original_key:
            original_key = host.replace('.', '_').replace('-', '_') if host else f"site_{len(new_api_site)}"
        
        # 确保detail字段
        detail = site.get('detail', '')
        if not detail:
            detail = generate_detail_from_api(site['api'])
        
        new_api_site[original_key] = {
            'api': site['api'],
            'name': site['name'],
            'is_adult': site.get('is_adult', False),
            'detail': detail
        }
    
    # 9. 更新katelyaTV_data
    katelyaTV_data['api_site'] = new_api_site
    
    # 10. 备份原始文件
    backup_path = katelyaTV_file_path + '.bak'
    try:
        with open(backup_path, 'w', encoding='utf-8') as f:
            json.dump({'api_site': original_api_site}, f, ensure_ascii=False, indent=2)
        print(f"\n原始文件已备份到: {backup_path}")
    except Exception as e:
        print(f"警告: 无法创建备份文件: {e}")
    
    # 11. 保存更新后的文件
    try:
        with open(katelyaTV_file_path, 'w', encoding='utf-8') as f:
            json.dump(katelyaTV_data, f, ensure_ascii=False, indent=2)
        print(f"更新后的文件已保存到: {katelyaTV_file_path}")
    except Exception as e:
        print(f"保存文件失败: {e}")
        return 0, 0, []
    
    # 12. 显示统计信息
    print(f"\n{'='*60}")
    print("katelyaTV.json更新完成!")
    print(f"{'='*60}")
    print(f"原始API数量: {len(original_api_site)}")
    print(f"更新后的API总数: {len(new_api_site)}")
    
    # 计算各类别的数量
    tv_success_count = len(tv_successful)
    av_success_count = len(av_successful)
    tv_failed_count = len(tv_failed)
    av_failed_count = len(av_failed)
    
    print(f"成功可用的API: {tv_success_count + av_success_count} 个")
    print(f"  - TV资源: {tv_success_count} 个")
    print(f"  - AV资源: {av_success_count} 个")
    print(f"失败的API: {tv_failed_count + av_failed_count} 个")
    print(f"  - TV资源: {tv_failed_count} 个")
    print(f"  - AV资源: {av_failed_count} 个")
    
    print(f"来自maya的API: {len(maya_apis)} 个")
    print(f"成功且不在maya中的API: {len(successful_non_maya_apis)} 个")
    
    # 显示名称转换示例
    print(f"\n名称转换示例:")
    # 收集一些示例
    tv_examples = []
    av_examples = []
    
    for key, site in list(new_api_site.items())[:20]:  # 只看前20个
        if site['is_adult'] and len(av_examples) < 3:
            av_examples.append((key, site['name']))
        elif not site['is_adult'] and len(tv_examples) < 3:
            tv_examples.append((key, site['name']))
    
    print(f"TV资源示例:")
    for i, (key, name) in enumerate(tv_examples, 1):
        print(f"  {i}. {key}: {name}")
    
    print(f"AV资源示例:")
    for i, (key, name) in enumerate(av_examples, 1):
        print(f"  {i}. {key}: {name}")
    
    # 显示最快的10个TV API
    if tv_successful:
        print(f"\n最快的10个TV资源API:")
        print(f"{'序号':<4} {'响应时间':<10} {'名称':<25} {'URL'}")
        print(f"{'-'*60}")
        for i, (result, site) in enumerate(tv_successful_sorted[:10], 1):
            name = site.get('name', '未命名')
            url = site.get('api', '无URL')
            print(f"{i:<4} {result['response_time']:<10}ms {name[:25]:<25} {url[:40]}...")
    
    # 显示最快的5个AV API（如果存在）
    if av_successful:
        print(f"\n最快的5个AV资源API:")
        print(f"{'序号':<4} {'响应时间':<10} {'名称':<25} {'URL'}")
        print(f"{'-'*60}")
        for i, (result, site) in enumerate(av_successful_sorted[:5], 1):
            name = site.get('name', '未命名')
            url = site.get('api', '无URL')
            print(f"{i:<4} {result['response_time']:<10}ms {name[:25]:<25} {url[:40]}...")
    
    # 显示被替换的API信息
    print(f"\n数据源统计:")
    print(f"- self.maya中的API: {len(maya_apis)} 个")
    print(f"- katelyaTV.json中的独有API: {len(all_hosts) - len(host_to_maya)} 个")
    print(f"- 被替换的重复API: {len(host_to_original) - (len(all_hosts) - len(host_to_maya))} 个")
    
    # 显示最终分类统计
    tv_total = tv_success_count + tv_failed_count
    av_total = av_success_count + av_failed_count
    print(f"\n内容分类统计:")
    print(f"- TV资源: {tv_total} 个 (成功: {tv_success_count}, 失败: {tv_failed_count})")
    print(f"- AV资源: {av_total} 个 (成功: {av_success_count}, 失败: {av_failed_count})")
    
    return tv_success_count + av_success_count, tv_failed_count + av_failed_count, successful_non_maya_apis

def save_add_api_json(base_path, db_successful_non_maya, omibox_successful_non_maya, katelyaTV_successful_non_maya):
    """保存新增的API到add_api.json文件，格式与self.maya相同"""
    
    # 合并所有文件的新增API
    all_successful_non_maya = db_successful_non_maya + omibox_successful_non_maya + katelyaTV_successful_non_maya
    
    if not all_successful_non_maya:
        print("没有新增的成功API，不创建add_api.json文件")
        return
    
    # 使用host去重
    host_to_api = {}
    for api in all_successful_non_maya:
        host = api.get('host')
        name = api.get('name')
        api_url = api.get('api')
        if host and name and api_url:
            host_to_api[host] = {'name': name, 'api': api_url}
    
    if not host_to_api:
        print("没有有效的API数据，不创建add_api.json文件")
        return
    
    # 创建字典格式，与self.maya相同
    add_api_dict = {}
    for host, api_info in host_to_api.items():
        add_api_dict[api_info['name']] = api_info['api']
    
    # 保存文件
    add_api_path = os.path.join(os.path.dirname(base_path), "add_api.json")
    try:
        with open(add_api_path, 'w', encoding='utf-8') as f:
            json.dump(add_api_dict, f, ensure_ascii=False, indent=2)
        print(f"\n新增API已保存到: {add_api_path}")
        print(f"新增API数量: {len(add_api_dict)}")
        
        # 显示新增的API列表
        print(f"\n新增的API列表:")
        print(f"{'序号':<4} {'名称':<25} {'URL'}")
        print(f"{'-'*60}")
        for i, (name, url) in enumerate(add_api_dict.items(), 1):
            print(f"{i:<4} {name[:25]:<25} {url[:50]}...")
            
    except Exception as e:
        print(f"保存add_api.json失败: {e}")

def main():
    # 设置文件路径
    db_file_path = "/storage/emulated/0/Lawcai/TVBoxx/dgtv/db.json"
    omibox_file_path = "/storage/emulated/0/Lawcai/TVBoxx/dgtv/omibox.json"
    katelyaTV_file_path = "/storage/emulated/0/Lawcai/TVBoxx/dgtv/katelyaTV.json"
    
    # 检查文件是否存在
    files_to_process = []
    
    if os.path.exists(db_file_path):
        files_to_process.append(('db.json', db_file_path, update_db_json))
    else:
        print(f"警告: 文件不存在 - {db_file_path}")
    
    if os.path.exists(omibox_file_path):
        files_to_process.append(('omibox.json', omibox_file_path, update_omibox_json))
    else:
        print(f"警告: 文件不存在 - {omibox_file_path}")
    
    if os.path.exists(katelyaTV_file_path):
        files_to_process.append(('katelyaTV.json', katelyaTV_file_path, update_katelyaTV_json))
    else:
        print(f"警告: 文件不存在 - {katelyaTV_file_path}")
    
    if not files_to_process:
        print("错误: 没有找到任何要处理的文件!")
        return
    
    total_successful = 0
    total_failed = 0
    db_successful_non_maya = []
    omibox_successful_non_maya = []
    katelyaTV_successful_non_maya = []
    
    # 更新所有文件
    for file_name, file_path, update_func in files_to_process:
        print(f"\n\n正在处理: {file_name}")
        if file_name == 'db.json':
            successful, failed, successful_non_maya = update_func(file_path, self_maya)
            db_successful_non_maya = successful_non_maya
        elif file_name == 'omibox.json':
            successful, failed, successful_non_maya = update_func(file_path, self_maya)
            omibox_successful_non_maya = successful_non_maya
        elif file_name == 'katelyaTV.json':
            successful, failed, successful_non_maya = update_func(file_path, self_maya)
            katelyaTV_successful_non_maya = successful_non_maya
            
        total_successful += successful
        total_failed += failed
    
    # 保存新增的API到add_api.json
    save_add_api_json(db_file_path, db_successful_non_maya, omibox_successful_non_maya, katelyaTV_successful_non_maya)
    
    print(f"\n{'='*60}")
    print("所有文件更新完成!")
    print(f"{'='*60}")
    print(f"总计成功可用的API: {total_successful} 个")
    print(f"总计失败的API: {total_failed} 个")
    print(f"处理的文件数量: {len(files_to_process)} 个")
    
    # 与self.maya比较
    maya_count = len(self_maya)
    total_unique_apis = total_successful + total_failed
    total_successful_non_maya = len(db_successful_non_maya) + len(omibox_successful_non_maya) + len(katelyaTV_successful_non_maya)
    print(f"\n与self.maya比较:")
    print(f"- self.maya中的API数量: {maya_count} 个")
    print(f"- 合并后总API数量: {total_unique_apis} 个")
    print(f"- 新增且成功的API数量: {total_successful_non_maya} 个")

if __name__ == "__main__":
    main()