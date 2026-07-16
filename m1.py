# 是這一個
# 用plus 直播，plus_d影片 wordc文字雲分析 plus_p情緒分析
# 先跑plus_p再跑plus或plus_d

import sys
from cmtld import fetch_live_chat_messages, get_video_details, fetch_video_comments
from svcm import save_messages_to_csv
import time

API_KEY = "AIzaSyAtR8mp_SMbICgA8GqOi7ja5qbADBvotT4"
VIDEO_ID = input("影片ID，網址的v=後面那一串英文及數字組合，例如pOAzzX44XSk")

def main(video_id):
    # 獲取影片類型和識別碼
    video_type, identifier = get_video_details(video_id)
    
    # 用於追蹤已經處理過的留言 ID 和 nextPageToken
    processed_message_ids = set()
    processed_tokens = set()

    # 設定您希望的固定間隔時間 (秒)，例如 4 秒鐘
    fixed_polling_interval = 4  # 您可以將這裡的時間更改為更長的值

    if video_type == "live":
        # 直播影片，從 liveChat 中提取留言
        live_chat_id = identifier
        next_page_token = None
        while True:
            # 從 YouTube API 獲取留言
            messages, next_page_token, polling_interval = fetch_live_chat_messages(live_chat_id)
            
            # 如果沒有留言，則結束請求
            if not messages:
                print("沒有新的留言，檢查是否有 `nextPageToken` 並等待下一頁。")
                if not next_page_token:  # 如果 `nextPageToken` 為 None，則結束請求
                    print("直播留言結束，沒有更多留言。")
                    break

            # 檢查每條留言是否已經處理過
            new_messages = []
            for msg in messages:
                message_id = msg["timestamp"] + msg["author"]  # 用留言的時間戳和作者作為唯一標識符
                if message_id not in processed_message_ids:
                    new_messages.append(msg)
                    processed_message_ids.add(message_id)

            # 如果有新的留言，保存並顯示
            if new_messages:
                save_messages_to_csv(new_messages)
                for msg in new_messages:
                    print(f"{msg['author']} [{msg['timestamp']}]: {msg['message']}")

            # 如果沒有 `nextPageToken`，結束請求
            if not next_page_token:
                print("已經到達留言的最後一頁，結束請求。")
                break  # 用 break 跳出循環，開始處理普通影片留言

            # 如果已經處理過這個 nextPageToken，結束請求
            if next_page_token in processed_tokens:
                print("發現重複的 nextPageToken，結束請求。")
                break  # 用 break 跳出循環，開始處理普通影片留言

            # 記錄當前的 nextPageToken
            processed_tokens.add(next_page_token)

            # 等待固定的間隔時間，再進行下一次請求
            print(f"等待 {fixed_polling_interval} 秒，等待下一頁留言...")
            time.sleep(fixed_polling_interval)

        # 直播結束後開始處理影片的留言（首播後的留言）
        print("直播結束，開始擷取首播後的留言...")
        next_page_token = None
        while True:
            comments= fetch_video_comments(video_id)

            # 如果沒有留言，則結束請求
            if not comments:
                print("沒有新的留言，結束請求。")
                break  # 用 break 跳出循環，結束程式

            # 檢查每條留言是否已經處理過
            new_comments = []
            for comment in comments:
                message_id = comment["timestamp"] + comment["author"]  # 用留言的時間戳和作者作為唯一標識符
                if message_id not in processed_message_ids:
                    new_comments.append(comment)
                    processed_message_ids.add(message_id)

            # 如果有新的留言，保存並顯示
            if new_comments:
                save_messages_to_csv(new_comments)
                for comment in new_comments:
                    print(f"{comment['author']} [{comment['timestamp']}]: {comment['message']}")

            # 如果沒有 `nextPageToken`，結束請求
            if not next_page_token:
                print("已經到達留言的最後一頁，結束請求。")
                break  # 用 break 跳出循環，結束程式

            # 如果已經處理過這個 nextPageToken，結束請求
            if next_page_token in processed_tokens:
                print("發現重複的 nextPageToken，結束請求。")
                break  # 用 break 跳出循環，結束程式

            # 記錄當前的 nextPageToken
            processed_tokens.add(next_page_token)

            # 等待固定的間隔時間，再進行下一次請求
            print(f"等待 {fixed_polling_interval} 秒...")
            time.sleep(fixed_polling_interval)

    else:
        # 普通影片，從 comments 中提取留言
        print(f"Fetching comments for the video: {identifier}")
        next_page_token = None
        while True:
            comments= fetch_video_comments(video_id)
            
            # 如果沒有留言，則結束請求
            if not comments:
                print("沒有新的留言，結束請求。")
                sys.exit()  # 用 sys.exit() 結束程式

            # 檢查每條留言是否已經處理過
            new_comments = []
            for comment in comments:
                message_id = comment["timestamp"] + comment["author"]  # 用留言的時間戳和作者作為唯一標識符
                if message_id not in processed_message_ids:
                    new_comments.append(comment)
                    processed_message_ids.add(message_id)

            # 如果有新的留言，保存並顯示
            if new_comments:
                save_messages_to_csv(new_comments)
                for comment in new_comments:
                    print(f"{comment['author']} [{comment['timestamp']}]: {comment['message']}")

            # 如果沒有 `nextPageToken`，結束請求
            if not next_page_token:
                print("已經到達留言的最後一頁，結束請求。")
                sys.exit()  # 用 sys.exit() 結束程式

            # 如果已經處理過這個 nextPageToken，結束請求
            if next_page_token in processed_tokens:
                print("發現重複的 nextPageToken，結束請求。")
                sys.exit()  # 用 sys.exit() 結束程式

            # 記錄當前的 nextPageToken
            processed_tokens.add(next_page_token)

            # 等待固定的間隔時間，再進行下一次請求
            print(f"等待 {fixed_polling_interval} 秒...")
            time.sleep(fixed_polling_interval)


if __name__ == "__main__":
    main(VIDEO_ID)
