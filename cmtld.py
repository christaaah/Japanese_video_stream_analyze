from googleapiclient.discovery import build
from datetime import datetime
import pytz

# 初始化 YouTube API
API_KEY = "AIzaSyAtR8mp_SMbICgA8GqOi7ja5qbADBvotT4"
youtube = build("youtube", "v3", developerKey=API_KEY)

def get_video_details(video_id):
    """
    使用 videoId 獲取影片詳細信息，檢查是否為直播或首播結束後的普通影片。
    """
    response = youtube.videos().list(
        part="snippet,liveStreamingDetails",
        id=video_id
    ).execute()

    if "items" not in response or len(response["items"]) == 0:
        raise Exception("無法找到影片。")

    video_details = response["items"][0]
    live_streaming_details = video_details.get("liveStreamingDetails")
    snippet_details = video_details.get("snippet")
    
    # 檢查影片是否為直播或首播
    live_broadcast_content = snippet_details.get("liveBroadcastContent")
    
    if live_streaming_details and live_broadcast_content != "none":
        # 影片是直播或正在進行的首播
        live_chat_id = live_streaming_details.get("activeLiveChatId")
        if not live_chat_id:
            raise Exception("影片沒有啟用聊天室。")
        return "live", live_chat_id
    else:
        # 影片是普通影片或首播結束後的影片
        return "video", video_details["snippet"]["title"]


def fetch_live_chat_messages(live_chat_id):
    """
    使用 continuation 參數從 YouTube API 獲取直播留言。
    """
    response = youtube.liveChatMessages().list(
        liveChatId=live_chat_id,
        part="snippet,authorDetails"
    ).execute()

    messages = []
    for item in response.get("items", []):
        author = item["authorDetails"]["displayName"]
        message = item["snippet"]["displayMessage"]
        
        # 提取時間戳並轉換為可讀時間，處理時區
        timestamp_usec = item["snippet"]["publishedAt"]
        timestamp = datetime.strptime(timestamp_usec, "%Y-%m-%dT%H:%M:%S.%f%z")
        taipei_time = timestamp.astimezone(pytz.timezone('Asia/Taipei')).strftime('%Y-%m-%d %H:%M:%S')
        messages.append({
            "author": author,
            "message": message,
            "timestamp": taipei_time  # 保存轉換後的時間戳
        })

    next_page_token = response.get("nextPageToken")
    polling_interval = response["pollingIntervalMillis"] / 1000  # 轉換為秒
    return messages, next_page_token, polling_interval

def fetch_video_comments(video_id):
    """
    獲取影片留言，首播結束後，會像普通影片一樣處理留言。
    """
    comments = []
    next_page_token = None
    
    while True:
        # 每次請求中，檢查是否有下一頁的 token
        response = youtube.commentThreads().list(
            part="snippet,replies",
            videoId=video_id,
            textFormat="plainText",
            pageToken=next_page_token  # 傳入上一頁的 nextPageToken
        ).execute()

        for item in response.get("items", []):
            author = item["snippet"]["topLevelComment"]["snippet"]["authorDisplayName"]
            message = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            
            timestamp_usec = item["snippet"]["topLevelComment"]["snippet"]["publishedAt"]
            
            # 處理時間戳格式
            if timestamp_usec.endswith('Z'):
                timestamp_usec = timestamp_usec[:-1] + '+00:00'
            
            try:
                timestamp = datetime.strptime(timestamp_usec, "%Y-%m-%dT%H:%M:%S%z")
                taipei_time = timestamp.astimezone(pytz.timezone('Asia/Taipei')).strftime('%Y-%m-%d %H:%M:%S')
            except ValueError as e:
                print(f"Timestamp error: {timestamp_usec}, {e}")
                continue  # 若有錯誤，跳過這條留言

            comments.append({
                "author": author,
                "message": message,
                "timestamp": taipei_time
            })

        # 檢查是否有下一頁的留言
        next_page_token = response.get("nextPageToken")
        if not next_page_token:
            break  # 若沒有下一頁則退出循環

    return comments  # 返回所有留言

