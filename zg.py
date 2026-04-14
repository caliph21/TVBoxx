import requests
import json
import os
import re

# 使用当前工作目录
base_dir = os.path.join(os.getcwd(), "zg")
os.makedirs(base_dir, exist_ok=True)
os.makedirs(os.path.join(base_dir, "jar"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "js"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "json"), exist_ok=True)

print(f"文件将保存到: {base_dir}")

def download_file(url, local_path, is_jar=False):
    """下载文件并返回是否成功"""
    try:
        print(f"正在下载: {url}")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=30)
        if response.status_code == 200:
            # 检查文件大小，如果太小可能是错误页面
            content_length = len(response.content)
            if content_length < 100:
                print(f"⚠ 警告: 文件太小 ({content_length} 字节)，可能下载失败")
            
            with open(local_path, 'wb') as f:
                f.write(response.content)
            
            # 验证是否是有效的jar/zip文件
            if is_jar and content_length > 0:
                # 检查文件头，ZIP文件以 PK 开头
                if response.content[:2] == b'PK':
                    print(f"✓ 保存到: {local_path} (有效的JAR文件)")
                    return True
                else:
                    print(f"⚠ 警告: 文件可能不是有效的JAR文件，但仍已保存: {local_path}")
                    print(f"  文件头: {response.content[:20]}")
                    return True
            else:
                print(f"✓ 保存到: {local_path}")
                return True
        else:
            print(f"✗ 下载失败: {url} - 状态码: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ 下载异常: {url} - {str(e)}")
        return False

def fix_json_content(content):
    """修复JSON内容"""
    lines = []
    for line in content.split('\n'):
        if line.strip().startswith('//') and not line.strip().startswith('//**'):
            continue
        if '//' in line and not '"' in line.split('//')[0]:
            line = line.split('//')[0]
        lines.append(line)
    
    content = '\n'.join(lines)
    content = re.sub(r',\s*}', '}', content)
    content = re.sub(r',\s*]', ']', content)
    content = content.replace('\x00', '')
    
    return content

# 步骤1: GET请求获取JSON文件
print("=" * 50)
print("步骤1: 获取JSON文件")
print("=" * 50)

url = "https://caliph21.v.nxog.top/m/?ou=ou=公众号装歌app&mz=index&jar=index&b=caliph21"
headers = {
    'Host': 'caliph21.v.nxog.top',
    'accept-encoding': 'gzip',
    'user-agent': 'okhttp/5.0.0-alpha.14'
}

try:
    response = requests.get(url, headers=headers, timeout=30)
    response.encoding = 'utf-8'
    
    if response.status_code == 200:
        raw_content = response.text
        print(f"原始内容长度: {len(raw_content)} 字符")
        
        fixed_content = fix_json_content(raw_content)
        
        try:
            json_data = json.loads(fixed_content)
            print(f"✓ JSON解析成功")
            print(f"共有 {len(json_data.get('sites', []))} 个站点")
            
            json_path = os.path.join(base_dir, "zg.json")
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
            print(f"✓ 修复后的JSON已保存到: {json_path}")
            
        except json.JSONDecodeError as e:
            print(f"✗ JSON解析失败: {e}")
            exit(1)
        
    else:
        print(f"✗ 获取JSON失败: {response.status_code}")
        exit(1)
        
except Exception as e:
    print(f"✗ 请求异常: {str(e)}")
    exit(1)

# 步骤2: 下载相关文件
print("\n" + "=" * 50)
print("步骤2: 下载相关文件")
print("=" * 50)

downloaded_count = 0
failed_files = []

# 下载logo
if 'logo' in json_data and json_data['logo']:
    print(f"\n下载Logo:")
    logo_url = json_data['logo']
    local_logo = os.path.join(base_dir, "logo.png")
    if download_file(logo_url, local_logo):
        json_data['logo'] = "./logo.png"
        downloaded_count += 1
    else:
        failed_files.append(('logo', logo_url))

# 下载spider (jar文件)
if 'spider' in json_data and json_data['spider']:
    spider_url = json_data['spider'].split(';')[0] if ';' in json_data['spider'] else json_data['spider']
    if spider_url.startswith('http'):
        print(f"\n下载Spider Jar:")
        local_spider = os.path.join(base_dir, "jar", "spider.jar")
        if download_file(spider_url, local_spider, is_jar=True):
            json_data['spider'] = "./jar/spider.jar"
            downloaded_count += 1
        else:
            failed_files.append(('spider', spider_url))
            # 保留原URL
            print(f"⚠ spider.jar下载失败，保留原URL")

# 处理sites中的文件
print("\n处理Sites中的文件:")
for i, site in enumerate(json_data.get('sites', [])):
    name = site.get('name', f'site_{i}')
    key = site.get('key', f'site_{i}')
    print(f"\n[{i+1}] {name} (key: {key})")
    
    # 特殊处理豆瓣相关的jar
    is_douban = '豆瓣' in name or 'douban' in key.lower()
    
    # 1. 下载jar文件
    if 'jar' in site and site['jar'] and isinstance(site['jar'], str):
        jar_url = site['jar'].split(';')[0] if ';' in site['jar'] else site['jar']
        if jar_url.startswith('http'):
            safe_name = re.sub(r'[^\w\-_\.]', '_', key)
            jar_filename = f"{safe_name}.jar"
            local_jar = os.path.join(base_dir, "jar", jar_filename)
            
            print(f"  下载JAR: {jar_url}")
            if download_file(jar_url, local_jar, is_jar=True):
                site['jar'] = f"./jar/{jar_filename}"
                downloaded_count += 1
            else:
                failed_files.append((f'{key}_jar', jar_url))
                print(f"  ⚠ JAR下载失败，保留原URL")
    
    # 2. 下载ext中的文件
    if 'ext' in site:
        ext = site['ext']
        
        # ext是字符串URL
        if isinstance(ext, str) and ext.startswith('http'):
            if ext.endswith('.txt') or ext.endswith('.json') or ext.endswith('.js'):
                safe_name = re.sub(r'[^\w\-_\.]', '_', key)
                if ext.endswith('.txt'):
                    filename = f"{safe_name}.txt"
                    target_dir = base_dir
                    local_path = f"./{filename}"
                elif ext.endswith('.json'):
                    filename = f"{safe_name}.json"
                    target_dir = os.path.join(base_dir, "json")
                    local_path = f"./json/{filename}"
                elif ext.endswith('.js'):
                    filename = f"{safe_name}.js"
                    target_dir = os.path.join(base_dir, "js")
                    local_path = f"./js/{filename}"
                else:
                    filename = f"{safe_name}_ext.txt"
                    target_dir = base_dir
                    local_path = f"./{filename}"
                
                local_file = os.path.join(target_dir, filename)
                if download_file(ext, local_file):
                    site['ext'] = local_path
                    downloaded_count += 1
                else:
                    failed_files.append((f'{key}_ext', ext))
        
        # ext是字典
        elif isinstance(ext, dict):
            for ext_key, value in ext.items():
                if isinstance(value, str) and value.startswith('http'):
                    if value.endswith('.txt') or value.endswith('.json') or value.endswith('.js'):
                        safe_name = re.sub(r'[^\w\-_\.]', '_', f"{key}_{ext_key}")
                        if value.endswith('.txt'):
                            filename = f"{safe_name}.txt"
                            target_dir = base_dir
                            local_path = f"./{filename}"
                        elif value.endswith('.json'):
                            filename = f"{safe_name}.json"
                            target_dir = os.path.join(base_dir, "json")
                            local_path = f"./json/{filename}"
                        elif value.endswith('.js'):
                            filename = f"{safe_name}.js"
                            target_dir = os.path.join(base_dir, "js")
                            local_path = f"./js/{filename}"
                        else:
                            filename = f"{safe_name}.txt"
                            target_dir = base_dir
                            local_path = f"./{filename}"
                        
                        local_file = os.path.join(target_dir, filename)
                        if download_file(value, local_file):
                            site['ext'][ext_key] = local_path
                            downloaded_count += 1
                        else:
                            failed_files.append((f'{key}_{ext_key}', value))
    
    # 3. 下载api中的js文件
    if 'api' in site and isinstance(site['api'], str):
        api = site['api']
        if api.startswith('http') and (api.endswith('.js') or '.js?' in api):
            safe_name = re.sub(r'[^\w\-_\.]', '_', key)
            js_filename = f"{safe_name}.js"
            local_js = os.path.join(base_dir, "js", js_filename)
            if download_file(api, local_js):
                site['api'] = f"./js/{js_filename}"
                downloaded_count += 1
            else:
                failed_files.append((f'{key}_api', api))

# 步骤3: 保存修改后的JSON
print("\n" + "=" * 50)
print("步骤3: 保存修改后的JSON")
print("=" * 50)

modified_path = os.path.join(base_dir, "zg_modified.json")
with open(modified_path, 'w', encoding='utf-8') as f:
    json.dump(json_data, f, ensure_ascii=False, indent=2)
print(f"✓ 修改后的JSON已保存到: {modified_path}")

# 步骤4: 统计信息
print("\n" + "=" * 50)
print("下载完成统计")
print("=" * 50)

jar_count = len(os.listdir(os.path.join(base_dir, "jar"))) if os.path.exists(os.path.join(base_dir, "jar")) else 0
js_count = len(os.listdir(os.path.join(base_dir, "js"))) if os.path.exists(os.path.join(base_dir, "js")) else 0
json_count = len(os.listdir(os.path.join(base_dir, "json"))) if os.path.exists(os.path.join(base_dir, "json")) else 0
logo_exists = os.path.exists(os.path.join(base_dir, "logo.png"))

print(f"下载文件统计:")
if logo_exists:
    print(f"  ✓ Logo: logo.png")
print(f"  ✓ JAR文件: {jar_count} 个")
print(f"  ✓ JS文件: {js_count} 个")
print(f"  ✓ JSON文件: {json_count} 个")
print(f"  总计成功: {downloaded_count} 个文件")

if failed_files:
    print(f"\n⚠ 下载失败的文件 ({len(failed_files)} 个):")
    for name, url in failed_files[:10]:  # 只显示前10个
        print(f"  - {name}: {url[:80]}...")
    if len(failed_files) > 10:
        print(f"  ... 还有 {len(failed_files)-10} 个")

print(f"\n文件保存位置: {base_dir}/")
print(f"  - zg.json (原始修复后)")
print(f"  - zg_modified.json (路径修改后)")
print(f"  - logo.png")
print(f"  - jar/ - JAR文件目录 ({jar_count}个文件)")
print(f"  - js/ - JS文件目录 ({js_count}个文件)")
print(f"  - json/ - JSON配置文件目录 ({json_count}个文件)")

# 显示JAR文件列表
if jar_count > 0:
    print(f"\nJAR文件列表:")
    for jar_file in os.listdir(os.path.join(base_dir, "jar"))[:10]:
        file_path = os.path.join(base_dir, "jar", jar_file)
        file_size = os.path.getsize(file_path)
        print(f"  - {jar_file} ({file_size} 字节)")

print("\n✓ 所有操作完成!")
print("\n提示: 豆瓣1.jar和spider.jar如果打不开，可能是因为:")
print("  1. 服务器返回的是HTML错误页面")
print("  2. 文件已损坏或格式不正确")
print("  3. 需要特殊的Cookie或Headers")
print("  建议手动检查这些URL是否可访问")