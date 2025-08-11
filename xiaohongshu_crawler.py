from DrissionPage import ChromiumPage, ChromiumOptions
import time
import random
import json
import re
import os
from fake_useragent import UserAgent

#能监听到小红书博主的粉丝数据，但是第一次需要扫码登陆，之后不需要
#需要增加sign in功能

class XiaohongshuScraper:
    def __init__(self, user_id):
        self.user_id = user_id
        self.user_url = f"https://www.xiaohongshu.com/user/profile/{user_id}"
        self.ua = UserAgent()
        self.login_status_file = "xiaohongshu_login_status.json"
        
    def setup_anti_detection(self):
        """设置反检测配置"""
        print("🔧 设置反检测配置...")
        
        co = ChromiumOptions()
        
        # 基础反检测设置
        co.set_argument('--no-sandbox')
        co.set_argument('--disable-dev-shm-usage')
        co.set_argument('--disable-blink-features=AutomationControlled')
        co.set_argument('--disable-extensions')
        co.set_argument('--disable-plugins')
        co.set_argument('--window-size=1920,1080')
        co.set_argument('--start-maximized')
        
        # 设置真实的User-Agent
        user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        co.set_argument(f'--user-agent={user_agent}')
        
        # 设置语言和地区
        co.set_argument('--lang=zh-CN')
        co.set_argument('--accept-lang=zh-CN,zh;q=0.9,en;q=0.8')
        
        # 禁用WebDriver检测
        co.set_argument('--excludeSwitches=enable-automation')
        co.set_argument('--useAutomationExtension=false')
        
        return co
    
    # def check_login_status(self):
    #     """检查登录状态"""
    #     try:
    #         if os.path.exists(self.login_status_file):
    #             with open(self.login_status_file, 'r', encoding='utf-8') as f:
    #                 status = json.load(f)
    #                 return status.get('is_logged_in', False)
    #         return False
    #     except Exception as e:
    #         print(f"❌ 读取登录状态失败: {e}")
    #         return False
    
    # def save_login_status(self, is_logged_in):
    #     """保存登录状态"""
    #     try:
    #         status = {
    #             'is_logged_in': is_logged_in,
    #             'login_time': time.strftime('%Y-%m-%d %H:%M:%S') if is_logged_in else None
    #         }
    #         with open(self.login_status_file, 'w', encoding='utf-8') as f:
    #             json.dump(status, f, ensure_ascii=False, indent=2)
    #         print(f"💾 登录状态已保存: {'已登录' if is_logged_in else '未登录'}")
    #     except Exception as e:
    #         print(f"❌ 保存登录状态失败: {e}")
    
    def signin(self, driver):
        """登录功能"""
        print("🔐 开始登录流程...")
        
        try:
            # 访问小红书主页
            print("📱 访问小红书主页...")
            driver.get("https://www.xiaohongshu.com")
            
            # 等待页面初始加载
            print("⏳ 等待页面初始加载...")
            time.sleep(5)
            
            # 等待动态内容加载（你提到的10秒后加载的元素）
            print("⏳ 等待动态内容加载（可能需要10-15秒）...")
            
            # 查找登录相关元素
            login_selectors = [
                '[class*="login_modal"]',
                '[class*="login_reason"]',
                '[class*="verify"]',
                '[class*="captcha"]'
            ]
            
            login_flag = False
            max_wait_time = 20  # 最多等待20秒
            check_interval = 2   # 每2秒检查一次
            
            for attempt in range(max_wait_time // check_interval):
                print(f"🔍 第 {attempt + 1} 次检查动态元素...")
                
                for selector in login_selectors:
                    try:
                        login_elem = driver.ele(selector, timeout=1)
                        if login_elem:
                            print(f"⚠️ 检测到需要处理的元素: {selector}")
                            print("请手动完成验证码验证或登录...")
                            print("完成后按回车继续...")
                            
                            # 等待用户手动处理
                            input("按回车继续...")
                            time.sleep(3)
                            login_flag = True
                            break
                    except:
                        continue
                
                if login_flag:
                    break
                    
                # 等待下一次检查
                time.sleep(check_interval)

            if not login_flag:
                print("✅ 未检测到需要处理的验证码或登录页面")
                return True  # 改为True，表示可以继续
                
            return True
                
        except Exception as e:
            print(f"❌ 登录过程出错: {e}")
            return False
    
    def simulate_human_behavior(self, driver):
        """模拟人类行为"""
        print("🤖 模拟人类行为...")
        
        # 随机延迟
        delay = random.uniform(2, 5)
        print(f"等待 {delay:.1f} 秒...")
        time.sleep(delay)
        
        # 随机滚动
        # scroll_count = random.randint(2, 4)
        # for i in range(scroll_count):
        #     scroll_distance = random.randint(300, 700)
        #     print(f"滚动 {scroll_distance}px...")
        #     driver.scroll.to(scroll_distance)
        #     time.sleep(random.uniform(0.8, 2))
        
        # 回到顶部
        # driver.scroll.to(0)
        driver.scroll.to_top()
        time.sleep(random.uniform(1, 2))
    
    def handle_captcha(self, driver):
        """处理验证码"""
        print("🔍 检查验证码...")
        
        try:
            # 检查页面标题是否包含验证码相关信息
            page_title = driver.title
            print(f"当前页面标题: {page_title}")
            
            # 检查是否有验证码相关的元素或标题
            captcha_indicators = [
                "验证码", "captcha", "verify", "robot", "滑动验证"
            ]
            
            is_captcha_page = any(indicator in page_title.lower() for indicator in captcha_indicators)
            
            if is_captcha_page:
                print("⚠️ 检测到验证码页面")
                print("请手动完成验证码验证...")
                input("完成后按回车继续...")
                time.sleep(3)
                return True
            else:
                print("✅ 未检测到验证码")
                return False
        except Exception as e:
            print(f"检查验证码时出错: {e}")
            return False
    
    def extract_user_info_from_page(self, driver):
        """从页面中提取用户信息"""
        user_info = {}
        
        try:
            print("📊 开始提取用户信息...")
            
            # 等待页面加载完成
            time.sleep(3)
            
            # 尝试获取用户昵称
            nickname_selectors = [
                '.user-name', 
                '.username', 
                '[class*="name"]',
                'h1',
                '.profile-name'
            ]
            
            for selector in nickname_selectors:
                try:
                    nickname_elem = driver.ele(selector, timeout=2)
                    if nickname_elem:
                        user_info['nickname'] = nickname_elem.text.strip()
                        print(f"👤 用户昵称: {user_info['nickname']}")
                        break
                except:
                    continue
            
            # 尝试获取粉丝数
            user_info_selector = ['.user-interactions']
            for selector in user_info_selector:
                try:
                    user_info_elem = driver.ele(selector, timeout=2)
                    if user_info_elem:
                        parsed_info=user_info_elem.text.strip().split('\n')
                        for info in parsed_info:
                            if '粉丝' in info:
                                try:
                                    user_info['fans_num'] = int(info.split('粉丝')[0])
                                except:
                                    user_info['fans_num'] = info.split('粉丝')[0]
                            elif '关注' in info:
                                try:
                                    user_info['following_num'] = int(info.split('关注')[0])
                                except:
                                    user_info['following_num'] = info.split('关注')[0]
                            elif '获赞' in info:
                                try:
                                    user_info['total_likes_num'] = int(info.split('获赞')[0])
                                except:
                                    user_info['total_likes_num'] = info.split('获赞')[0]
                        print(f"👤 用户信息: {user_info['user_info']}")
                except:
                    continue

            
            return user_info
            
        except Exception as e:
            print(f"❌ 提取用户信息失败: {e}")
            return {"error": str(e)}
    
    
    # def save_data(self, data, filename):
    #     """保存数据到文件"""
    #     try:
    #         with open(filename, 'w', encoding='utf-8') as f:
    #             json.dump(data, f, ensure_ascii=False, indent=2)
    #         print(f"💾 数据已保存到 {filename}")
    #     except Exception as e:
    #         print(f"❌ 保存数据失败: {e}")
    
    def reset_login_status(self):
        """重置登录状态"""
        try:
            if os.path.exists(self.login_status_file):
                os.remove(self.login_status_file)
                print("🔄 登录状态已重置")
            else:
                print("ℹ️ 登录状态文件不存在")
        except Exception as e:
            print(f"❌ 重置登录状态失败: {e}")
    
    def scrape(self):
        """主爬取方法"""
        print("🚀 开始小红书用户信息爬取...")
        print(f"🎯 目标用户: {self.user_id}")
        print(f"🔗 目标URL: {self.user_url}")
        
        driver = None
        try:
            # 设置反检测
            co = self.setup_anti_detection()
            
            # 创建浏览器实例
            print("🌐 启动浏览器...")
            driver = ChromiumPage(co)
            
            # 执行反检测脚本
            print("🛡️ 执行反检测脚本...")
            driver.run_js("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            driver.run_js("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
            driver.run_js("Object.defineProperty(navigator, 'languages', {get: () => ['zh-CN', 'zh', 'en']})")
            
            # 检查并处理登录/验证码
            print("🔐 检查登录状态和验证码...")
            # login_success = self.signin(driver)
            # if not login_success:
            #     return {"error": "登录/验证码处理失败，无法继续爬取"}
            # else:
            #     print("✅ 登录检查完成，继续爬取")
            
            # 访问页面
            print(f"📱 访问页面: {self.user_url}")
            driver.get(self.user_url)
            
            # 检查验证码
            if self.handle_captcha(driver):
                print("✅ 验证码处理完成")
            
            # 模拟人类行为
            self.simulate_human_behavior(driver)
            
            # 从页面直接提取用户信息
            user_info = self.extract_user_info_from_page(driver)
            
            # 构建结果
            result = {
                'user_id': self.user_id,
                'url': self.user_url,
                'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S'),
                'user_info': user_info
            }
            
            # 保存结果
            # self.save_data(result, f'xiaohongshu_{self.user_id}_result.json')
            
            return result['user_info']['fans_num']
            
        except Exception as e:
            print(f"❌ 爬取失败: {e}")
            return {"error": str(e)}
        
        finally:
            # 关闭浏览器
            if driver:
                try:
                    driver.quit()
                    print("🔒 浏览器已关闭")
                except:
                    pass


def scrape_main(user_id):
    scraper = XiaohongshuScraper(user_id)
    return scraper.scrape()

def main():
    # 小红书用户ID示例
    user_id_list = ["5e7957590000000001009c8c","596ef3ea50c4b409bd92989f","5b6d80ea4149810001ddc7d6"]  # 请替换为实际的用户ID
    
    
    for user_id in user_id_list:
        scraper = XiaohongshuScraper(user_id)
        result = scraper.scrape()
        
        print("\n" + "="*50)
        print("📊 爬取结果")
        print("="*50)
        
        if 'error' not in result:
            user_info = result['user_info']
            if 'error' not in user_info:
                print("✅ 爬取成功！")
                print(f"👤 用户昵称: {user_info.get('nickname', '未获取到')}")
                print(f"📈 粉丝数: {user_info.get('fans_num', '未获取到')}")
                
            else:
                print(f"❌ 用户信息提取失败: {user_info['error']}")
        else:
            print(f"❌ 爬取失败: {result['error']}")
        
        # 在每个用户爬取之间添加延迟
        if user_id != user_id_list[-1]:  # 不是最后一个用户
            print("⏱️ 等待5秒后继续下一个用户...")
            time.sleep(5)

if __name__ == "__main__":
    main() 