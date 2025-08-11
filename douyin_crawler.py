from DrissionPage import ChromiumPage, ChromiumOptions
import time
import random
import json
import re
from fake_useragent import UserAgent

#能监听到抖音粉丝数据，但是可能要划一下验证码。第一次需要登陆，之后不需要

class DouyinScraper:
    def __init__(self, user_id):
        self.user_id = user_id
        self.user_url = f"https://www.douyin.com/user/{user_id}?from_tab_name=main"
        self.ua = UserAgent()
        
    def setup_anti_detection(self):
        """设置反检测配置"""
        print("设置反检测配置...")
        
        # 创建Chrome配置
        co = ChromiumOptions()
        
        # 基础反检测设置
        co.set_argument('--no-sandbox')
        co.set_argument('--disable-dev-shm-usage')
        co.set_argument('--disable-blink-features=AutomationControlled')
        co.set_argument('--disable-extensions')
        co.set_argument('--disable-plugins')
        co.set_argument('--disable-images')  # 禁用图片加载加快速度
        co.set_argument('--disable-javascript')  # 禁用JavaScript（如果需要的话）
        co.set_argument('--window-size=1920,1080')
        co.set_argument('--start-maximized')
        
        # 设置随机User-Agent
        user_agent = self.ua.random
        co.set_argument(f'--user-agent={user_agent}')
        print(f"使用User-Agent: {user_agent}")
        
        # 设置语言和地区
        co.set_argument('--lang=zh-CN')
        co.set_argument('--accept-lang=zh-CN,zh;q=0.9,en;q=0.8')
        
        # 禁用WebDriver检测
        co.set_argument('--disable-blink-features=AutomationControlled')
        co.set_argument('--excludeSwitches=enable-automation')
        co.set_argument('--useAutomationExtension=false')
        
        # 设置代理（如果需要的话）
        # co.set_argument('--proxy-server=http://your-proxy:port')
        
        return co
    
    def simulate_human_behavior(self, driver):
        """模拟人类行为"""
        print("模拟人类行为...")
        
        # 随机延迟
        time.sleep(random.uniform(2, 5))
        
        # # 随机滚动
        for i in range(random.randint(2, 5)):
            scroll_distance = random.randint(300, 800)
            driver.scroll(scroll_distance)
            time.sleep(random.uniform(0.5, 2))
        
        # # 随机鼠标移动（模拟）
        driver.scroll.to_top()  # 回到顶部
        time.sleep(random.uniform(1, 3))
        
        # # 随机点击页面空白处（避免点击重要元素）
        # try:
        #     driver.click('body', by='css')
        #     time.sleep(random.uniform(0.5, 1.5))
        # except:
        #     pass
    
    def handle_captcha(self, driver):
        """处理验证码"""
        print("检查是否有验证码...")
        
        try:
            # 检查页面标题是否为"验证码中间页"
            page_title = driver.title
            print(f"当前页面标题: {page_title}")
            
            if page_title == "验证码中间页":
                print("⚠️ 检测到验证码中间页")
                print("请手动完成验证码验证...")
                print("完成后按回车继续...")
                
                # 等待用户手动处理验证码
                input("按回车继续...")
                time.sleep(3)
                return True
            else:
                print("✅ 未检测到验证码页面")
                return False
        except Exception as e:
            print(f"检查验证码时出错: {e}")
            return False
    
    def extract_user_data(self, json_data):
        """从JSON响应中提取用户数据"""
        try:
            if isinstance(json_data, str):
                data = json.loads(json_data)
            else:
                data = json_data
            
            user_info = {}
            
            # 提取用户基本信息
            if 'user' in data:
                user = data['user']
                user_info['nickname'] = user.get('nickname', '未知')
                user_info['unique_id'] = user.get('unique_id', '未知')
                user_info['signature'] = user.get('signature', '无')
                user_info['follower_count'] = user.get('follower_count', 0)
                user_info['following_count'] = user.get('following_count', 0)
                user_info['total_favorited'] = user.get('total_favorited', 0)
                user_info['video_count'] = user.get('video_count', 0)
                
                # 提取头像信息
                if 'avatar_thumb' in user and user['avatar_thumb']:
                    user_info['avatar_url'] = user['avatar_thumb'].get('url_list', [])[0] if user['avatar_thumb'].get('url_list') else '无'
                
                # 提取认证信息
                user_info['is_verified'] = user.get('is_verified', False)
                user_info['verification_type'] = user.get('verification_type', 0)
            
            # 提取状态信息
            user_info['status_code'] = data.get('status_code', 0)
            user_info['status_msg'] = data.get('status_msg', '')
            
            return user_info
            
        except Exception as e:
            print(f"解析JSON数据失败: {e}")
            return {"error": str(e), "raw_data": json_data}
    
    def save_data(self, data, filename):
        """保存数据到文件"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"数据已保存到 {filename}")
        except Exception as e:
            print(f"保存数据失败: {e}")
    
    def scrape(self):
        """主爬取方法"""
        #print("开始高级Douyin爬取...")
        print(f"目标用户: {self.user_id}")
        
        try:
            # 设置反检测配置
            co = self.setup_anti_detection()
            
            # 创建浏览器实例
            driver = ChromiumPage(co)
            
            # 执行反检测脚本
            driver.run_js("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            driver.run_js("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
            driver.run_js("Object.defineProperty(navigator, 'languages', {get: () => ['zh-CN', 'zh', 'en']})")
            
            # 开始监听网络请求
            #print("开始监听网络请求...")
            driver.listen.start('aweme/v1/web/user/profile/other/')
            
            # 访问页面
            #print(f"访问页面: {self.user_url}")
            driver.get(self.user_url)
            
            # 模拟人类行为
            self.simulate_human_behavior(driver)
            
            # 检查验证码
            if self.handle_captcha(driver):
                print("验证码处理完成，继续监听...")
            
            # 等待API响应
            #print("等待API响应...")
            response = driver.listen.wait(timeout=30)
            
            if response:
                #print("获取到API响应！")
                json_data = response.response.body
                
                # 提取用户数据
                user_data = self.extract_user_data(json_data)
                
                # 添加元数据
                result = {
                    'user_id': self.user_id,
                    'url': self.user_url,
                    'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S'),
                    'user_data': user_data,
                    'raw_response': json_data
                }
                
                # 保存数据
                # self.save_data(result, 'douyin_result.json')
                
                return result['user_data']['follower_count']
            else:
                #print("未获取到API响应")
                return {"error": "未获取到API响应"}
                
        except Exception as e:
            #print(f"爬取失败: {e}")
            return {"error": str(e)}
        
        finally:
            # 关闭浏览器
            try:
                driver.quit()
                #print("浏览器已关闭")
            except:
                pass

def scrape_main(user_id):
    scraper = DouyinScraper(user_id)
    return scraper.scrape()

def main():
    # 使用Douyin用户ID
    user_id_list = [
        "MS4wLjABAAAAjo5pouhiV7I05mfx5nxwgzL1PCAj-mbo1TS3ARfpUio",
        "MS4wLjABAAAAZ0UQfKf1Pgogro029mUTfjXySSZ6sUeRoNf7_Pw0ohE",
    ]       
    for user_id in user_id_list:
        scraper = DouyinScraper(user_id)
        result = scraper.scrape()
    
        print("\n=== 爬取结果 ===")
        if 'error' not in result:
            user_data = result['user_data']
            print("爬取成功！")
            print(f"用户昵称: {user_data.get('nickname', '未知')}")
            print(f"用户ID: {user_data.get('unique_id', '未知')}")
            print(f"粉丝数: {user_data.get('follower_count', 0)}")
            print(f"关注数: {user_data.get('following_count', 0)}")
            print(f"获赞数: {user_data.get('total_favorited', 0)}")
            print(f"视频数: {user_data.get('video_count', 0)}")
            print(f"签名: {user_data.get('signature', '无')}")
        else:
            print(f"爬取失败: {result['error']}")

if __name__ == "__main__":
    main() 