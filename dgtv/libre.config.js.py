import json
import os
from pypinyin import lazy_pinyin, Style

def create_libre_config():
    # 定义文件路径
    json_file = '/storage/emulated/0/via/api_ok_items_last.json'
    js_file = '/storage/emulated/0/via/libre.config.js'
    
    try:
        # 读取 JSON 文件
        with open(json_file, 'r', encoding='utf-8') as f:
            api_data = json.load(f)
        
        # 构建 JS 文件内容
        js_content = """// API站点配置
const API_SITES = {
    testSource: {
        api: 'https://www.example.com/api.php/provide/vod',
        name: '空内容测试源',
        adult: true
    }"""
        
        # 添加 JSON 中的数据
        for key, value in api_data.items():
            # 将 key 转换为汉语拼音
            # 保留非中文字符，只转换中文部分
            pinyin_key = ''
            for char in key:
                if '\u4e00' <= char <= '\u9fff':  # 判断是否为中文字符
                    # 转换为拼音，不带声调
                    pinyin = lazy_pinyin(char, style=Style.NORMAL)[0]
                    pinyin_key += pinyin
                else:
                    pinyin_key += char
            
            # 判断 name 的第一个字符是否为 '🔅'
            adult_value = 'false' if key and key[0] == '🔅' else 'true'
            
            js_content += f""",
    {pinyin_key[1:-1]}: {{
        api: '{value}',
        name: '{key}',
        adult: {adult_value}
    }}"""
        
        js_content += """
    //ARCHIVE https://telegra.ph/APIs-08-12
};"""
        
        # 写入 JS 文件
        with open(js_file, 'w', encoding='utf-8') as f:
            f.write(js_content)
        
        print(f"成功创建 {js_file}")
        print(f"添加了 {len(api_data)} 个 API 站点")
        
    except ImportError:
        print("错误: 需要安装 pypinyin 库")
        print("请运行: pip install pypinyin")
    except FileNotFoundError:
        print(f"错误: 文件 {json_file} 不存在")
    except json.JSONDecodeError:
        print(f"错误: {json_file} 不是有效的 JSON 文件")
    except Exception as e:
        print(f"发生错误: {e}")

# 执行函数
if __name__ == "__main__":
    create_libre_config()