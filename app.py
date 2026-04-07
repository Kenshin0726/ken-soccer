import streamlit as st
import pandas as pd
import numpy as np

# 1. タイトルと説明
st.title("⚽️ プレミアリーグ勝敗予想アプリ")
st.write("最新データに基づいたシミュレーションを行います。")

# 2. データの読み込み
@st.cache_data # 毎回読み込むと遅いのでキャッシュする
def load_data():
    url = "https://www.football-data.co.uk/mmz4281/2526/E0.csv"
    df = pd.read_csv(url)
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
    return df

df = load_data()

# 3. チーム選択
teams = sorted(df['HomeTeam'].unique())
col1, col2 = st.columns(2)
with col1:
    home_team = st.selectbox("ホームチーム", teams, index=teams.index('Arsenal') if 'Arsenal' in teams else 0)
with col2:
    away_team = st.selectbox("アウェイチーム", teams, index=teams.index('Man City') if 'Man City' in teams else 1)

# 4. 予想ボタン
if st.button("予想シミュレーションを実行"):
    # 本来はここに詳細な計算を入れますが、まずは動作確認！
    st.info(f"{home_team} vs {away_team} の計算を開始します...")
    
    # 簡易計算（平均得点を使用）
    home_avg = df[df['HomeTeam'] == home_team]['FTHG'].mean()
    away_avg = df[df['AwayTeam'] == away_team]['FTAG'].mean()
    
    # シミュレーション
    h_scores = np.random.poisson(home_avg, 10000)
    a_scores = np.random.poisson(away_avg, 10000)
    
    # 結果表示
    h_win = np.mean(h_scores > a_scores)
    a_win = np.mean(a_scores > h_scores)
    draw = np.mean(h_scores == a_scores)
    
    st.metric(f"{home_team} の勝率", f"{h_win:.1%}")
    st.metric(f"{away_team} の勝率", f"{a_win:.1%}")
    st.write(f"引き分けの確率: {draw:.1%}")