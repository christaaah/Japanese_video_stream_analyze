import re
import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from janome.tokenizer import Tokenizer

# 讀取 CSV 檔案
df = pd.read_csv('chat_messages1.csv', encoding='utf-8')

# 函数：忽略 : 和 : 之间的文字
def remove_colon_text(text):
    if not isinstance(text, str):
        return text
    return re.sub(r':[^:]*:', '', text)
df['message'] = df['message'].apply(remove_colon_text)
# 使用 Janome 进行日文分词
tokenizer = Tokenizer()

# 合并非空留言为一个字符串
text = ' '.join(df['message'].dropna().astype(str))

# 允许的品词（名词、动词、形容词）
allowed_pos = ['名詞', '動詞', '形容詞']

# 分词并去除单个平假名
filtered_tokens = []
for token in tokenizer.tokenize(text):
    base_form = token.base_form
    part_of_speech = token.part_of_speech
    
    # 检查词性是否允许，且过滤掉单个平假名
    if any(part_of_speech.startswith(pos) for pos in allowed_pos) and len(base_form) > 1:
        # 如果是单个平假名字符（即一个字符的平假名），则忽略
        if not re.match(r'^[\u3040-\u309F]{1}$', base_form):
            filtered_tokens.append(base_form)

# 将有效的分词连接为一个字符串
tokenized_text = ' '.join(filtered_tokens)

# 生成词云
wordcloud = WordCloud(
    font_path='C:/Windows/Fonts/msgothic.ttc',  # 确保指定正确的字体路径
    width=800,
    height=400,
    background_color='white',
    prefer_horizontal=1.0 , # 设置竖排文字的概率
    colormap='nipy_spectral_r'
).generate(tokenized_text)

"""
nipy_spectral_r
tab10_r：包含 10 种颜色的颜色映射，适合绘制分类数据。
tab20_r：包含 20 种颜色的颜色映射，适合绘制分类数据。
magma: 从黑色到红色的颜色渐变，适合强烈的视觉效果。
YlGnBu
1. viridis：一種平滑的顏色漸變，適合大多數用途。
2. plasma：具有高對比度的顏色映射，從紫色到黃色的漸變。
3. inferno：從黑色到黃色的顏色漸變，適合強烈的視覺效果。
4. magma：從黑色到紅色的漸變，顏色較為柔和。
5. cividis：適合色盲使用者的顏色映射，提供良好的可讀性。
6. coolwarm：從藍色到紅色的漸變，適合表達對比。
7. spring：從粉色到綠色的漸變。
8. summer：從綠色到黃色的漸變。
9. autumn：從紅色到黃色的漸變。
10. winter：從藍色到綠色的漸變。
"""


# 显示词云
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.show()

# 保存词云图片
wordcloud.to_file('wordcloud.png')
