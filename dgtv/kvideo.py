from pprint import pprint
import json
import os
from urllib.parse import urlparse

# 读取文件
file_path = "/storage/emulated/0/via/api_ok_items_last.json"

# 检查文件是否存在
if not os.path.exists(file_path):
    print(f"文件不存在: {file_path}")
    print("请确保文件存在或路径正确")
    exit(1)

# 读取文件内容
with open(file_path, 'r', encoding='utf-8') as f:
    t = json.load(f)

result = []

# 遍历字典并创建新格式
for i, (name, baseUrl) in enumerate(t.items(), start=1):
    # 判断第一个字符是否是'🔅' - 根据你的描述，有🔅的是premium
    if name.startswith('🔅'):
        group = "normal"
        
    else:
        group = "premium"
    
    # 使用URL的域名部分作为id
    try:
        parsed_url = urlparse(baseUrl)
        domain = parsed_url.netloc
        # 去掉www.前缀
        if domain.startswith('www.'):
            domain = domain[4:]
        # 取第一个点前的部分作为id，替换特殊字符
        id_name = domain.split('.')[0]
        # 替换可能存在的特殊字符
        id_name = id_name.replace('-', '_')
    except Exception as e:
        print(f"解析URL {baseUrl} 时出错: {e}")
        # 如果解析失败，使用简单的清理方法
        clean_name = name.strip('🔅ᴴ').lower()
        id_name = clean_name.replace(' ', '_').replace('-', '_')
    #"id": id_name,
    item = {
        "id": name,
        "name": name,  # 名字不要动
        "baseUrl": baseUrl,
        "group": group,
        "enabled": True,
        "priority": i
    }
    result.append(item)

# 保存结果到源目录的kvideo.json文件
output_path = os.path.join(os.path.dirname(file_path), "kvideo.json")
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print(f"处理完成！")
print(f"原始数据来自: {file_path}")
print(f"转换后的数据已保存到: {output_path}")
print(f"共处理了 {len(result)} 条数据")

# 打印结果预览
print("\n数据预览:")
for item in result[:3]:  # 只显示前3条作为预览
    print(f"- {item['name']}: id={item['id']}, group={item['group']}, priority={item['priority']}")

if len(result) > 3:
    print(f"... 还有 {len(result)-3} 条数据")