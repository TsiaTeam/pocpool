import os
import re
import time
import requests
import urllib3
import random
urllib3.disable_warnings()
requests.packages.urllib3.disable_warnings()
import string


image_link_pattern = r'!\[.*?\]\((http[s]?://.*?)\)'
order_set = {i for i in range(1, 500000)} 
# 定义一个列表来保存 .md 文件的路径
md_files = []

def generate_random_string(length=5):
    # 字符集合，包含大小写字母和数字
    characters = string.ascii_letters + string.digits
    # 从字符集合中随机选择 length 个字符组成字符串
    return ''.join(random.choice(characters) for _ in range(length))


def download_image(url, save_path):
    try:
        response = requests.get(url, verify=False)
        response.raise_for_status()
        with open(save_path, 'wb') as file:
            file.write(response.content)
    except Exception as e:
        print(f"下载图片失败: {url}, 错误: {e}")



# 遍历当前目录及其子目录
for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        if file.endswith(".md"):
            images_dir = os.path.join(root, "images")
            if not os.path.exists(images_dir):
                os.makedirs(images_dir)
            # 获取文件的绝对路径并添加到列表中
            md_files.append(os.path.join(root, file))


# 输出所有找到的 .md 文件路径
for md_file in md_files:
    try:
        print("准备打开：" + md_file)
        with open(md_file, 'r', encoding='utf-8') as file:
            content = file.read()

        image_links = re.findall(image_link_pattern, content)
        if image_links:
            images_dir = os.path.join(os.path.dirname(md_file), 'images')
            for image_url in image_links:
                images_name = generate_random_string() + os.path.basename(image_url)
                local_image_path = os.path.join(images_dir, images_name)
                download_image(image_url, local_image_path)
                local_image_md_link = f'(images/{images_name})'
                content = content.replace(f'({image_url})', local_image_md_link)

            with open(md_file, 'w', encoding='utf-8') as file:
                file.write(content)
                print(f"更新了 Markdown 文件: {md_file}")
        else:
            print(f"未找到外链图片: {md_file}")

    except Exception as e:
        result = open('result.txt', 'a')
        result.write(str(e) + '\n')
        result.close()
        continue



