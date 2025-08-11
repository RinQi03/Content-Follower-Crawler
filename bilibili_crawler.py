import requests
from bs4 import BeautifulSoup
import json

class BilibiliScraper:
    def __init__(self, user_id):
        self.user_id = user_id
        self.base_url = "https://api.bilibili.com/x/web-interface/card"
        self.SESSDATA = "d8e154f1%2C1770135969%2Cf57d5%2A81CjAm0nZpsfIv5_UhmwL70ZHy0rca7gMSHNhjaYY8afQWBhb5YxQdMYstq77yXv_HKDwSVm1tM0tPQTJhOWoxY1ZuYnBGMXluNGI0ZGJISDlrZWdab3M2X0tzUU9lTm4za0VFZ1pTZWRwY3lKVUN1MTVEMFJNaXE5d05GVTlIY0lQNFg5QmxoaVdBIIEC"

    
    def get_fans_num(self):
        try:
            # 使用更完整的请求头
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
                "Accept-Encoding": "gzip, deflate, br",
                "Referer": "https://space.bilibili.com/",
                "Origin": "https://space.bilibili.com",
                "Connection": "keep-alive",
                "Sec-Fetch-Dest": "empty",
                "Sec-Fetch-Mode": "cors",
                "Sec-Fetch-Site": "same-site",
                "Cache-Control": "no-cache",
                "Pragma": "no-cache",
                # "Cookie": f"SESSDATA={self.SESSDATA}"
            }
            
            # 添加一些查询参数
            params = {
                "mid": self.user_id,
                "photo": "false"
            }
            
            response = requests.get(
                "https://api.bilibili.com/x/web-interface/card",
                params=params,
                headers=headers,
                timeout=10
            )
            
            # print(f"状态码: {response.status_code}")
            # print(f"请求URL: {response.url}")
            # print(f"响应头: {dict(response.headers)}")
            # print(f"响应内容: {response.text[:300]}...")
            
            # 检查状态码
            if response.status_code == 412:
                return "错误: 被B站反爬虫机制阻止 (状态码412)"
            elif response.status_code != 200:
                return f"错误: HTTP状态码 {response.status_code}"
            
            # 检查响应是否为空
            if not response.text.strip():
                return "错误: 服务器返回空响应"
            
            # 尝试解析JSON
            try:
                json_data = json.loads(response.text)
            except json.JSONDecodeError:
                return f"错误: 响应不是有效的JSON格式。内容: {response.text[:200]}"
            
            # 检查API返回的状态
            if json_data.get("code") != 0:
                return f"API错误: {json_data.get('message', '未知错误')}"
            
            # 检查数据结构
            if "data" not in json_data or "card" not in json_data["data"]:
                return f"错误: 响应数据结构不正确。完整响应: {json_data}"
            
            name = json_data["data"]["card"]["name"]
            fans = json_data["data"]["card"]["fans"]
            print(f"用户名: {name}, 粉丝数: {fans}")
            # return f"成功获取用户名: {name}, 粉丝数: {fans}"
            return fans
            
        except requests.exceptions.RequestException as e:
            return f"网络请求错误: {e}"
        except Exception as e:
            return f"其他错误: {e}"

def scrape_main(user_id):
    scraper = BilibiliScraper(user_id)
    return scraper.get_fans_num()

def main():
    # 使用数字ID而不是字符串
    user_id_list = [
        "2057170287","3546773068974595"
    ]
    for user_id in user_id_list:
        scraper = BilibiliScraper(user_id)  # 这是一个示例B站用户ID；AI海公子
        print(scraper.get_fans_num())
   

if __name__ == "__main__":
    main()
    
