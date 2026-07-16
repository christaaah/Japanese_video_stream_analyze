import pandas as pd
import matplotlib.pyplot as plt

# 讀取包含情緒標籤的 CSV 檔案
data = pd.read_csv('comments_with_sentiment.csv', encoding='utf-8')

# 將 timestamp 轉換為 datetime 格式
data['timestamp'] = pd.to_datetime(data['timestamp'])

# 1. 在單位時間內留言數量統計（以十分鐘為單位）
data['ten_min'] = data['timestamp'].dt.floor('10min')
comments_per_ten_min = data['ten_min'].value_counts().sort_index()

def plot_comments_per_ten_min(save_fig=False, show_fig=False):
    plt.figure(figsize=(10, 6))
    plt.plot(comments_per_ten_min.index, comments_per_ten_min.values, marker='o', linestyle='-', color='b')
    plt.title('Number of Comments Per 10 Minutes')
    plt.xlabel('Time (10-minute intervals)')
    plt.ylabel('Number of Comments')
    plt.xticks(comments_per_ten_min.index, comments_per_ten_min.index.strftime('%H:%M'), rotation=45)
    plt.grid()
    plt.tight_layout()
    if save_fig:
        plt.savefig('comments_per_ten_min.png')
    if show_fig:
        plt.show()
    plt.close()

plot_comments_per_ten_min(save_fig=True)

# 2. 重複留言次數分佈統計
def plot_comment_distribution(save_fig=False, show_fig=False):
    author_comment_counts = data['author'].value_counts()
    comment_count_distribution = author_comment_counts.value_counts().sort_index()
    
    plt.figure(figsize=(10, 6))
    plt.bar(comment_count_distribution.index, comment_count_distribution.values, color='purple')
    plt.title('Distribution of Comments Per User')
    plt.xlabel('Number of Comments')
    plt.ylabel('Number of Users')
    plt.xticks(comment_count_distribution.index)
    plt.grid(axis='y')
    plt.tight_layout()
    if save_fig:
        plt.savefig('comments_distribution.png')
    if show_fig:
        plt.show()
    plt.close()

plot_comment_distribution(save_fig=True)

# 3. 繪製情緒分佈圖
def plot_sentiment_distribution(save_fig=False, show_fig=False):
    sentiment_counts = data['sentiment'].value_counts()
    plt.figure(figsize=(8, 5))
    plt.bar(sentiment_counts.index, sentiment_counts.values, color=['green', 'red', 'blue'])
    plt.title('Sentiment Distribution')
    plt.xlabel('Sentiment')
    plt.ylabel('Number of Comments')
    plt.grid(axis='y')
    plt.tight_layout()
    if save_fig:
        plt.savefig('sentiment_distribution.png')
    if show_fig:
        plt.show()
    plt.close()

plot_sentiment_distribution(save_fig=True)

print("繪製完成，所有圖表已保存。")
