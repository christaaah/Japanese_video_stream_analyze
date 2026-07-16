import csv

def save_messages_to_csv(messages, filename="chat3.csv"):
    """
    將留言數據保存到 CSV 文件，並包含留言時間。
    """
    with open(filename, "a", encoding="utf-8", newline='') as csvfile:
        fieldnames = ["author", "message", "timestamp"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        # 如果文件是空的，寫入標題行
        if csvfile.tell() == 0:
            writer.writeheader()

        for msg in messages:
            writer.writerow({"author": msg["author"], "message": msg["message"], "timestamp": msg["timestamp"]})
