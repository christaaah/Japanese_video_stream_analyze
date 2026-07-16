import pandas as pd
from transformers import pipeline

# 讀取 CSV 檔案
data = pd.read_csv('chat_messages1.csv', encoding='utf-8')

# 設定情緒分析模型
sentiment = pipeline("sentiment-analysis", model="LoneWolfgang/bert-for-japanese-twitter-sentiment")

# 自定義修改 label 的函數
def adjust_label_based_on_keywords(text, sentiment_output):
    positive_keywords = ["草", "w", "わろた"]
    if any(keyword in text for keyword in positive_keywords):
        sentiment_output[0]['label'] = 'positive'
        sentiment_output[0]['score'] = sentiment_output[0]['score'] - 0.1
    return sentiment_output

# 對每條留言進行情緒分析
def analyze_sentiment(text):
    sentiment_result = sentiment(text)
    adjusted_result = adjust_label_based_on_keywords(text, sentiment_result)
    return adjusted_result[0]['label']

data['sentiment'] = data['message'].apply(analyze_sentiment)

# 儲存結果到新的 CSV 檔案
data.to_csv("comments_with_sentiment.csv", index=False)
print("情緒分析完成，已保存到 comments_with_sentiment.csv")
