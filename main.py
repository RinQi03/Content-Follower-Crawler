import bilibili_crawler
import douyin_crawler
import xiaohongshu_crawler
import pandas as pd

def read_data(file_path):
    df = pd.read_excel(file_path)
    return df

def get_write_data(data):
    for index, row in data.iterrows():
        user_id = row["ID"]
        platform = row["平台"]
        fans_num = 0
        try:
            if platform == "B站":
                fans_num = bilibili_crawler.scrape_main(user_id)
                print("main says", fans_num)
            elif platform == "抖音":
                fans_num = douyin_crawler.scrape_main(user_id)
                print("main says", fans_num)
            elif platform == "小红书":
                fans_num = xiaohongshu_crawler.scrape_main(user_id)
                print("main says", fans_num)
            else:
                fans_num = "未获取"
            data.at[index, "8.11粉丝量"] = fans_num
        except Exception as e:
            print(f"获取 {platform} 用户 {user_id} 数据时出错: {e}")
            data.at[index, '8.11粉丝量'] = '获取失败'  # 标记失败
    return data

def write_data(data, file_path):
    for index, row in data.iterrows():
        data.at[index, '8.11粉丝量'] = 100
    return data

def main():
    data = read_data("爬虫数据.xlsx")
    # print(data.info())
    # get_write_data(data)
    update_data = get_write_data(data)
    update_data.to_excel('结果.xlsx', index=False)

if __name__ == "__main__":
    main()