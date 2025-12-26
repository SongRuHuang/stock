import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import matplotlib.font_manager as fm


plt.rcParams['font.sans-serif'] = ['Taipei Sans TC Beta', 'Microsoft JhengHei', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False  

# 設定股票代碼與對應中文名稱
stocks = {
    '聯發科': '2454.TW',
    '資通': '2471.TW',
    '冠德': '2520.TW',
    '大立光': '3008.TW',
    '華碩': '2357.TW',
    '國泰金': '2882.TW'
}

# 設定時間區間：過去12個月
end_date = datetime.today()
start_date = end_date - timedelta(days=365)


returns_df = pd.DataFrame()

# 下載每檔股票的資料並計算報酬率
for name, symbol in stocks.items():
    data = yf.download(symbol, start=start_date, end=end_date, auto_adjust=True)
    data['Return'] = data['Close'].pct_change()
    returns_df[name] = data['Return']

# 移除有缺失值的行
returns_df.dropna(inplace=True)

# 計算相關係數矩陣
correlation_matrix = returns_df.corr()

# 顯示中文標籤的熱力圖
plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f",
            xticklabels=correlation_matrix.columns,
            yticklabels=correlation_matrix.index)
plt.title('12個月股價報酬率關係矩陣', fontsize=16)
plt.tight_layout()
plt.show()
