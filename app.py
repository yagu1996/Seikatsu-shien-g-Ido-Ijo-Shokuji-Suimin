import re
import streamlit as st
import streamlit.components.v1 as components

# 全クラス共通の Google Classroom トップURL（必要に応じて変更可能）
CLASSROOM_URL = "https://classroom.google.com/"

st.set_page_config(
    page_title="生活支援技術 移乗・移動ワークシート",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit 外枠も強制ライトモード＆余白ゼロに固定
st.markdown(
    """
    <style>
        :root, html, body, .stApp {
            color-scheme: light only !important;
            background-color: #f1f5f9 !important;
            color: #0f172a !important;
        }
        .block-container {
            padding: 0rem !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"], footer, #MainMenu {
            display: none !important;
        }
        iframe {
            border: none !important;
            width: 100% !important;
            background-color: #f1f5f9 !important;
            color-scheme: light only !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def apply_ruby(text: str) -> str:
    """{漢字|よみ} 記法を <ruby>漢字<rt>よみ</rt></ruby> に一括変換する"""
    return re.sub(
        r"\{([^\s{}|\"']+)\|([ぁ-んァ-ヶー]+)\}",
        r"<ruby>\1<rt>\2</rt></ruby>",
        text,
    )


RAW_HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="ja" style="color-scheme: light only !important;">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<meta name="color-scheme" content="light only">
<title>生活支援技術 ワークシート</title>
<style>
  :root {
    color-scheme: light only !important;
  }
  * {
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
    forced-color-adjust: none;
  }
  html, body {
    margin: 0;
    padding: 0;
    background-color: #f1f5f9 !important;
    color: #0f172a !important;
    font-family: -apple-system, BlinkMacSystemFont, "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic", sans-serif;
    font-size: 16px;
    line-height: 2.35;
  }
  ruby {
    ruby-align: center;
  }
  rt {
    font-size: 0.62em;
    color: #334155 !important;
    font-weight: 600;
    line-height: 1;
  }
  .app-shell {
    max-width: 720px;
    margin: 0 auto;
    padding-bottom: 96px;
    background-color: #f1f5f9 !important;
  }

  /* ヘッダー（高コントラスト） */
  .top-header {
    background-color: #1e3a8a !important;
    color: #ffffff !important;
    padding: 14px 16px 10px;
    position: sticky;
    top: 0;
    z-index: 100;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.18);
  }
  .top-header rt {
    color: #e2e8f0 !important;
  }
  .header-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }
  .app-title {
    margin: 0;
    font-size: 1.08rem;
    font-weight: 800;
    line-height: 2.1;
    color: #ffffff !important;
  }
  .progress-pill {
    background-color: #ffffff !important;
    color: #1e3a8a !important;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 800;
    line-height: 1.9;
    white-space: nowrap;
  }
  .progress-pill rt {
    color: #1e3a8a !important;
  }

  /* タブナビゲーション */
  .tab-bar {
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 4px;
    background-color: #e2e8f0 !important;
    padding: 6px 8px;
    position: sticky;
    top: 66px;
    z-index: 95;
    border-bottom: 1px solid #cbd5e1;
  }
  .tab-btn {
    appearance: none;
    border: 1px solid #cbd5e1;
    background-color: #ffffff !important;
    color: #1e293b !important;
    border-radius: 8px;
    padding: 6px 2px 4px;
    font-size: 0.78rem;
    font-weight: 700;
    line-height: 1.9;
    cursor: pointer;
    text-align: center;
  }
  .tab-btn.active {
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
    border-color: #1e40af !important;
  }
  .tab-btn.active rt {
    color: #ffffff !important;
  }

  /* コンテンツカード */
  .tab-panel {
    display: none;
    padding: 14px 12px;
  }
  .tab-panel.active {
    display: block;
  }
  .card {
    background-color: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1;
    border-radius: 14px;
    padding: 16px 14px;
    margin-bottom: 14px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
  }
  .card-title {
    margin: 0 0 10px 0;
    font-size: 1.05rem;
    font-weight: 800;
    color: #0f172a !important;
    border-left: 5px solid #1d4ed8;
    padding-left: 10px;
    line-height: 2.2;
  }
  .sub-note {
    font-size: 0.88rem;
    color: #334155 !important;
    margin: 0 0 12px 0;
    line-height: 2.2;
  }

  /* フォーム部品 */
  .field-block {
    margin-bottom: 16px;
    padding: 10px 12px;
    border-radius: 10px;
    background-color: #f8fafc !important;
    border: 1px solid #e2e8f0;
  }
  .field-block.missing-error {
    background-color: #fef2f2 !important;
    border: 2px solid #dc2626 !important;
  }
  .field-label {
    display: block;
    font-weight: 800;
    font-size: 0.95rem;
    margin-bottom: 6px;
    color: #0f172a !important;
  }
  .req-badge {
    display: inline-block;
    background-color: #dc2626 !important;
    color: #ffffff !important;
    font-size: 0.72rem;
    padding: 1px 7px;
    border-radius: 999px;
    margin-left: 6px;
    vertical-align: middle;
    line-height: 1.8;
  }
  .req-badge rt {
    color: #ffffff !important;
  }
  .text-input {
    width: 100%;
    padding: 12px 12px;
    font-size: 1rem;
    border: 2px solid #94a3b8;
    border-radius: 10px;
    background-color: #ffffff !important;
    color: #0f172a !important;
    color-scheme: light only !important;
  }
  .text-input::placeholder {
    color: #94a3b8 !important;
  }
  .text-input:focus {
    outline: none;
    border-color: #1d4ed8;
  }

  /* 選択ボタングリッド（クラス名・グループ・保存形式） */
  .choice-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
  }
  .choice-grid.group-grid {
    grid-template-columns: repeat(3, 1fr);
  }
  .choice-grid.format-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .choice-btn {
    appearance: none;
    background-color: #ffffff !important;
    color: #0f172a !important;
    border: 2px solid #94a3b8;
    border-radius: 10px;
    padding: 10px 6px 8px;
    font-size: 0.92rem;
    font-weight: 800;
    line-height: 2.0;
    cursor: pointer;
    text-align: center;
  }
  .choice-btn.selected {
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
    border-color: #1e3a8a !important;
  }
  .choice-btn.selected rt {
    color: #ffffff !important;
  }

  /* 穴埋め問題文と空欄ボタン */
  .q-paragraph {
    margin: 0 0 16px 0;
    font-size: 1rem;
    line-height: 2.65;
    color: #0f172a !important;
    background-color: #f8fafc !important;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
  }
  .blank-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 112px;
    margin: 2px 4px;
    padding: 3px 10px 2px;
    border: 2px dashed #2563eb;
    border-radius: 8px;
    background-color: #eff6ff !important;
    color: #1d4ed8 !important;
    font-weight: 800;
    font-size: 0.95rem;
    line-height: 2.0;
    cursor: pointer;
    vertical-align: baseline;
  }
  .blank-btn.filled {
    border-style: solid;
    background-color: #dbeafe !important;
    color: #1e3a8a !important;
  }
  .blank-btn.correct {
    border-style: solid;
    border-color: #15803d !important;
    background-color: #dcfce7 !important;
    color: #14532d !important;
  }
  .blank-btn.wrong {
    border-style: solid;
    border-color: #dc2626 !important;
    background-color: #fee2e2 !important;
    color: #991b1b !important;
  }

  /* ツールバー・ヒント・採点バー */
  .part-toolbar {
    display: flex;
    gap: 8px;
    margin-bottom: 12px;
    flex-wrap: wrap;
  }
  .sub-action-btn {
    appearance: none;
    background-color: #ffffff !important;
    color: #1e293b !important;
    border: 2px solid #64748b;
    border-radius: 10px;
    padding: 7px 12px 5px;
    font-size: 0.86rem;
    font-weight: 800;
    line-height: 2.0;
    cursor: pointer;
  }
  .sub-action-btn.check-btn {
    background-color: #0f172a !important;
    color: #ffffff !important;
    border-color: #0f172a !important;
  }
  .sub-action-btn.check-btn rt {
    color: #ffffff !important;
  }
  .hint-box {
    display: none;
    background-color: #fffbeb !important;
    color: #78350f !important;
    border: 2px solid #f59e0b;
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 12px;
    font-size: 0.9rem;
    line-height: 2.35;
  }
  .hint-box.open {
    display: block;
  }
  .score-box {
    display: none;
    background-color: #eff6ff !important;
    color: #1e3a8a !important;
    border: 2px solid #2563eb;
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 12px;
    font-weight: 800;
    font-size: 0.92rem;
    line-height: 2.2;
  }
  .score-box.open {
    display: block;
  }
  .case-box {
    background-color: #f0fdf4 !important;
    color: #14532d !important;
    border: 2px solid #16a34a;
    border-radius: 10px;
    padding: 12px;
    margin-bottom: 14px;
    font-size: 0.93rem;
    line-height: 2.45;
  }

  /* ボタン類 */
  .primary-btn {
    display: block;
    width: 100%;
    appearance: none;
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
    border: none;
    border-radius: 12px;
    padding: 13px 16px 11px;
    font-size: 1rem;
    font-weight: 800;
    line-height: 2.1;
    cursor: pointer;
    text-align: center;
    text-decoration: none;
    margin-top: 8px;
  }
  .primary-btn rt {
    color: #ffffff !important;
  }
  .secondary-btn {
    display: block;
    width: 100%;
    appearance: none;
    background-color: #0f172a !important;
    color: #ffffff !important;
    border: none;
    border-radius: 12px;
    padding: 12px 16px 10px;
    font-size: 0.96rem;
    font-weight: 800;
    line-height: 2.1;
    cursor: pointer;
    text-align: center;
    margin-top: 8px;
  }
  .secondary-btn rt {
    color: #ffffff !important;
  }
  .classroom-link-btn {
    display: block;
    width: 100%;
    background-color: #15803d !important;
    color: #ffffff !important;
    border: 2px solid #166534;
    border-radius: 12px;
    padding: 14px 16px 12px;
    font-size: 1.02rem;
    font-weight: 800;
    line-height: 2.1;
    text-align: center;
    text-decoration: none;
    margin-top: 10px;
  }
  .classroom-link-btn rt {
    color: #ffffff !important;
  }
  .reset-btn {
    appearance: none;
    background-color: #ffffff !important;
    color: #b91c1c !important;
    border: 2px solid #dc2626;
    border-radius: 10px;
    padding: 8px 14px 6px;
    font-size: 0.85rem;
    font-weight: 800;
    line-height: 2.0;
    cursor: pointer;
    margin-top: 10px;
  }
  .reset-btn rt {
    color: #b91c1c !important;
  }

  /* 警告バナー・成功バナー */
  .error-banner {
    display: none;
    background-color: #fef2f2 !important;
    color: #991b1b !important;
    border: 2px solid #dc2626;
    border-radius: 12px;
    padding: 12px 14px;
    margin-bottom: 14px;
    font-size: 0.92rem;
    line-height: 2.3;
  }
  .error-banner.open {
    display: block;
  }
  .error-banner rt {
    color: #991b1b !important;
  }
  .jump-info-btn {
    margin-top: 8px;
    appearance: none;
    background-color: #dc2626 !important;
    color: #ffffff !important;
    border: none;
    border-radius: 8px;
    padding: 8px 14px 6px;
    font-weight: 800;
    font-size: 0.88rem;
    line-height: 2.0;
    cursor: pointer;
  }
  .jump-info-btn rt {
    color: #ffffff !important;
  }
  .ok-banner {
    display: none;
    background-color: #dcfce7 !important;
    color: #14532d !important;
    border: 2px solid #15803d;
    border-radius: 12px;
    padding: 12px 14px;
    margin-top: 10px;
    font-weight: 800;
    font-size: 0.92rem;
    line-height: 2.25;
  }
  .ok-banner.open {
    display: block;
  }

  .textarea-box {
    width: 100%;
    min-height: 110px;
    padding: 10px 12px;
    font-size: 0.95rem;
    line-height: 1.8;
    border: 2px solid #94a3b8;
    border-radius: 10px;
    background-color: #ffffff !important;
    color: #0f172a !important;
    color-scheme: light only !important;
  }
  .summary-table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 10px;
    font-size: 0.92rem;
  }
  .summary-table th, .summary-table td {
    border: 1px solid #cbd5e1;
    padding: 8px 10px;
    text-align: left;
    background-color: #ffffff !important;
    color: #0f172a !important;
    line-height: 2.1;
  }
  .summary-table th {
    width: 38%;
    background-color: #f8fafc !important;
    font-weight: 800;
  }
  .text-missing {
    color: #dc2626 !important;
    font-weight: 800;
  }

  /* 下からスライドする語群シート */
  .sheet-backdrop {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.45);
    z-index: 200;
  }
  .sheet-backdrop.open {
    display: block;
  }
  .word-sheet {
    position: fixed;
    left: 0;
    right: 0;
    bottom: 0;
    max-width: 720px;
    margin: 0 auto;
    background-color: #ffffff !important;
    color: #0f172a !important;
    border-radius: 18px 18px 0 0;
    padding: 16px 14px 24px;
    max-height: 75vh;
    overflow-y: auto;
    z-index: 210;
    box-shadow: 0 -4px 20px rgba(15, 23, 42, 0.22);
    display: none;
  }
  .word-sheet.open {
    display: block;
  }
  .sheet-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 8px;
  }
  .sheet-title {
    font-weight: 800;
    font-size: 1rem;
    color: #0f172a !important;
  }
  .sheet-close-btn {
    appearance: none;
    background-color: #e2e8f0 !important;
    color: #0f172a !important;
    border: none;
    border-radius: 8px;
    padding: 6px 12px 4px;
    font-weight: 800;
    cursor: pointer;
    line-height: 2.0;
  }
  .word-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 8px;
    margin-bottom: 12px;
  }
  .word-option-btn {
    appearance: none;
    background-color: #f8fafc !important;
    color: #0f172a !important;
    border: 2px solid #94a3b8;
    border-radius: 10px;
    padding: 10px 8px 8px;
    font-size: 0.94rem;
    font-weight: 800;
    line-height: 2.15;
    cursor: pointer;
    text-align: center;
  }
  .word-option-btn.active-word {
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
    border-color: #1e3a8a !important;
  }
  .word-option-btn.active-word rt {
    color: #ffffff !important;
  }
</style>
</head>
<body>
<div class="app-shell">
  <!-- 上部固定ヘッダー -->
  <header class="top-header">
    <div class="header-row">
      <h1 class="app-title">{生活|せいかつ}{支援|しえん}{技術|ぎじゅつ}：{移乗|いじょう}・{睡眠|すいみん}・{食事|しょくじ}ワーク</h1>
      <span class="progress-pill" id="progressPill">{回答|かいとう} 0 / 40</span>
    </div>
  </header>

  <!-- タブメニュー -->
  <nav class="tab-bar">
    <button type="button" class="tab-btn active" data-tab="tab-info" onclick="switchTab('tab-info')">{基本|きほん}<br>{情報|じょうほう}</button>
    <button type="button" class="tab-btn" data-tab="tab-p1" onclick="switchTab('tab-p1')">Part 1</button>
    <button type="button" class="tab-btn" data-tab="tab-p2" onclick="switchTab('tab-p2')">Part 2</button>
    <button type="button" class="tab-btn" data-tab="tab-p3" onclick="switchTab('tab-p3')">Part 3</button>
    <button type="button" class="tab-btn" data-tab="tab-p4" onclick="switchTab('tab-p4')">Part 4</button>
    <button type="button" class="tab-btn" data-tab="tab-submit" onclick="switchTab('tab-submit')">{提出|ていしゅつ}</button>
  </nav>

  <!-- タブ1：基本情報 -->
  <section id="tab-info" class="tab-panel active">
    <div class="card">
      <h2 class="card-title">{学生|がくせい}{情報|じょうほう}の{入力|にゅうりょく}</h2>
      <p class="sub-note">{提出|ていしゅつ}に{必要|ひつよう}です。{最初|さいしょ}にえらんで{入力|にゅうりょく}してください。（{入力|にゅうりょく}した{内容|ないよう}はスマホに{自動|じどう}{保存|ほぞん}されます）</p>

      <!-- 1. クラス名（初期未選択） -->
      <div class="field-block" id="block-cls">
        <label class="field-label">クラス{名|めい}<span class="req-badge">{必須|ひっす}</span></label>
        <div class="choice-grid" id="clsGrid">
          <button type="button" class="choice-btn" data-val="26A" onclick="selectClass('26A')">26A</button>
          <button type="button" class="choice-btn" data-val="26B" onclick="selectClass('26B')">26B</button>
          <button type="button" class="choice-btn" data-val="27A" onclick="selectClass('27A')">27A</button>
          <button type="button" class="choice-btn" data-val="27B" onclick="selectClass('27B')">27B</button>
        </div>
      </div>

      <!-- 2. 学籍番号 -->
      <div class="field-block" id="block-sid">
        <label class="field-label" for="inputSid">{学籍|がくせき}{番号|ばんごう}<span class="req-badge">{必須|ひっす}</span></label>
        <input type="text" id="inputSid" class="text-input" placeholder="926xxxx" inputmode="latin" oninput="handleTextMeta()">
      </div>

      <!-- 3. 名前（ニックネーム） -->
      <div class="field-block" id="block-name">
        <label class="field-label" for="inputName">{名前|なまえ}（ニックネーム）<span class="req-badge">{必須|ひっす}</span></label>
        <input type="text" id="inputName" class="text-input" placeholder="タロウ" oninput="handleTextMeta()">
      </div>

      <!-- 4. グループ（先頭：個人ワーク・初期選択） -->
      <div class="field-block">
        <label class="field-label">グループ</label>
        <div class="choice-grid group-grid" id="grpGrid">
          <button type="button" class="choice-btn selected" data-val="個人ワーク" onclick="selectGroup('個人ワーク')">{個人|こじん}ワーク</button>
          <button type="button" class="choice-btn" data-val="1班" onclick="selectGroup('1班')">1{班|はん}</button>
          <button type="button" class="choice-btn" data-val="2班" onclick="selectGroup('2班')">2{班|はん}</button>
          <button type="button" class="choice-btn" data-val="3班" onclick="selectGroup('3班')">3{班|はん}</button>
          <button type="button" class="choice-btn" data-val="4班" onclick="selectGroup('4班')">4{班|はん}</button>
          <button type="button" class="choice-btn" data-val="5班" onclick="selectGroup('5班')">5{班|はん}</button>
          <button type="button" class="choice-btn" data-val="6班" onclick="selectGroup('6班')">6{班|はん}</button>
        </div>
      </div>

      <button type="button" class="primary-btn" onclick="switchTab('tab-p1')">Part 1 の{問題|もんだい}へ{進|すす}む →</button>
    </div>

    <div class="card">
      <h3 class="card-title">{学習|がくしゅう}の{進|すす}め{方|かた}</h3>
      <p class="sub-note">
        1. {問題文|もんだいぶん}の【 】をタップすると、{下|した}から{言葉|ことば}リストが{出|で}ます。<br>
        2. {正|ただ}しい{言葉|ことば}をタップして、40{問|もん}すべての{空欄|くうらん}をうめましょう。<br>
        3. {各|かく}パートの「{答|こた}え{合|あ}わせ」で{確認|かくにん}し、{最後|さいご}に「{提出|ていしゅつ}」タブから{保存|ほぞん}またはコピーして Google Classroom に{提出|ていしゅつ}します。
      </p>
      <button type="button" class="reset-btn" onclick="resetAllData()">■ {入力|にゅうりょく}データをリセット（{最初|さいしょ}からやり{直|なお}す）</button>
    </div>
  </section>

  <!-- タブ2：Part 1（【1】〜【10】） -->
  <section id="tab-p1" class="tab-panel">
    <div class="card">
      <h2 class="card-title">Part 1：ボディメカニクスと{片麻痺|かたまひ}の{基礎|きそ}（【1】〜【10】）</h2>
      <div class="part-toolbar">
        <button type="button" class="sub-action-btn" onclick="toggleHint('hint1')">● ヒントを{見|み}る</button>
        <button type="button" class="sub-action-btn check-btn" onclick="gradePart(1)">✓ {答|こた}え{合|あ}わせ</button>
      </div>
      <div id="hint1" class="hint-box">
        ・<strong>{支持|しじ}{基底|きてい}{面|めん}</strong>：{足|あし}を{開|ひら}いてつくる、{床|ゆか}を{支|ささ}える{面積|めんせき}の{広|ひろ}さ。<br>
        ・<strong>{健側|けんそく}と{患側|かんそく}</strong>：{麻痺|まひ}がない{側|がわ}が「{健側|けんそく}」、{麻痺|まひ}がある{側|がわ}が「{患側|かんそく}」。<br>
        ・<strong>{残存|ざんぞん}{機能|きのう}</strong>：{障害|しょうがい}があっても、{今|いま}{自分|じぶん}でできる{力|ちから}のこと。
      </div>
      <div id="score1" class="score-box"></div>

      <p class="q-paragraph">
        {介護者|かいごしゃ}が{腰痛|ようつう}を{予防|よぼう}し、{小|ちい}さな{力|ちから}で{安全|あんぜん}に{介助|かいじょ}する{技術|ぎじゅつ}をボディメカニクスといいます。{足|あし}を{前後|ぜんご}・{左右|さゆう}に{開|ひら}いて<span class="blank-slot" data-q="1"></span>を{広|ひろ}くし、{膝|ひざ}を{曲|ま}げて{腰|こし}を{落|お}とし、<span class="blank-slot" data-q="2"></span>を{低|ひく}くします。
      </p>
      <p class="q-paragraph">
        {利用者|りようしゃ}と{介護者|かいごしゃ}の{身体|からだ}をできるだけ{近|ちか}づけ、ベッドとの<span class="blank-slot" data-q="3"></span>を{小|ちい}さくして{動|うご}かします。また、{腰|こし}だけをひねると{痛|いた}めるため、{足先|あしさき}を{移動|いどう}する{方向|ほうこう}に{向|む}けて{身体|からだ}の<span class="blank-slot" data-q="4"></span>を{防|ふせ}ぎます。
      </p>
      <p class="q-paragraph">
        {身体|からだ}の{片側|かたがわ}に{麻痺|まひ}がある{利用者|りようしゃ}の{場合|ばあい}、{麻痺|まひ}のない{動|うご}かしやすい{側|がわ}を<span class="blank-slot" data-q="5"></span>、{麻痺|まひ}のある{側|がわ}を<span class="blank-slot" data-q="6"></span>と{呼|よ}びます。すべてを{介護者|かいごしゃ}がやるのではなく、{利用者|りようしゃ}の<span class="blank-slot" data-q="7"></span>を{活|い}かすことが{自立|じりつ}につながります。
      </p>
      <p class="q-paragraph">
        ベッドの{端|はし}から{立|た}ち{上|あ}がるときは、{両方|りょうほう}の<span class="blank-slot" data-q="8"></span>がしっかり{床|ゆか}についているか{確認|かくにん}し、{頭|あたま}を{膝|ひざ}より{前|まえ}に{出|だ}す<span class="blank-slot" data-q="9"></span>の{動|うご}きで{自然|しぜん}に{立|た}ち{上|あ}がります。{介助|かいじょ}の{前|まえ}には{必|かなら}ず{説明|せつめい}し、{本人|ほんにん}の<span class="blank-slot" data-q="10"></span>を{得|え}ます。
      </p>

      <button type="button" class="primary-btn" onclick="switchTab('tab-p2')">Part 2 の{問題|もんだい}へ{進|すす}む →</button>
    </div>
  </section>

  <!-- タブ3：Part 2（【11】〜【22】） -->
  <section id="tab-p2" class="tab-panel">
    <div class="card">
      <h2 class="card-title">Part 2：{移乗|いじょう}の{福祉|ふくし}{用具|ようぐ}と{車|くるま}いすの{姿勢|しせい}（【11】〜【22】）</h2>
      <div class="part-toolbar">
        <button type="button" class="sub-action-btn" onclick="toggleHint('hint2')">● ヒントを{見|み}る</button>
        <button type="button" class="sub-action-btn check-btn" onclick="gradePart(2)">✓ {答|こた}え{合|あ}わせ</button>
      </div>
      <div id="hint2" class="hint-box">
        ・<strong>シートとボードの{違|ちが}い</strong>：シートは「{滑|すべ}る{布|ぬの}」、ボードは「{橋渡|はしわた}しする{硬|かた}い{板|いた}」。<br>
        ・<strong>{仙骨|せんこつ}{座|ずわ}り</strong>：お{尻|しり}が{前|まえ}に{滑|すべ}った{浅|あさ}い{座|すわ}り{方|かた}。{褥瘡|じょくそう}（{床|とこ}ずれ）の{原因|げんいん}になります。<br>
        ・<strong>{背抜|せぬ}き</strong>：{座|すわ}り{直|なお}したあと、{背中|せなか}を{一度|いちど}シートからはなして{皮膚|ひふ}のつっぱりをとるケア。
      </div>
      <div id="score2" class="score-box"></div>

      <p class="q-paragraph">
        ベッドの{上|うえ}で{身体|からだ}の{位置|いち}を{整|ととの}えるときは、{滑|すべ}りやすい{布製|ぬのせい}の<span class="blank-slot" data-q="11"></span>を{敷|し}くと{摩擦|まさつ}が{減|へ}り、{皮膚|ひふ}を{守|まも}れます。ベッドから{車|くるま}いすへ{座|すわ}ったまま{横|よこ}に{移|うつ}るときは、{硬|かた}い{板状|いたじょう}の<span class="blank-slot" data-q="12"></span>を{橋渡|はしわた}しにして{移動|いどう}します。
      </p>
      <p class="q-paragraph">
        {立|た}ち{上|あ}がれるが{足踏|あしぶ}み（{方向|ほうこう}{転換|てんかん}）が{難|むずか}しい{人|ひと}には{足元|あしもと}に<span class="blank-slot" data-q="13"></span>を{置|お}き、{自力|じりき}で{座|すわ}るのが{難|むずか}しい{場合|ばあい}は{身体|からだ}を{吊|つ}り{上|あ}げる<span class="blank-slot" data-q="14"></span>を{活用|かつよう}します。
      </p>
      <p class="q-paragraph">
        {車|くるま}いすへ{移乗|いじょう}する{前|まえ}には、{車輪|しゃりん}が{動|うご}かないよう<span class="blank-slot" data-q="15"></span>をかけ、{足|あし}がぶつからないよう{足乗|あしの}せ{台|だい}の<span class="blank-slot" data-q="16"></span>を{上|あ}げておきます。{車|くるま}いすはベッドの{健側|けんそく}に<span class="blank-slot" data-q="17"></span>の{角度|かくど}で{置|お}きます。
      </p>
      <p class="q-paragraph">
        お{尻|しり}が{前|まえ}にずれた{浅|あさ}い{座|すわ}り{方|かた}を<span class="blank-slot" data-q="18"></span>といい、そのままにすると{皮膚|ひふ}が{傷|きず}つく<span class="blank-slot" data-q="19"></span>（{床|とこ}ずれ）ができやすくなります。{深|ふか}く{座|すわ}ったあとは{背中|せなか}のつっぱりをとる<span class="blank-slot" data-q="20"></span>を{行|おこな}い、{膝|ひざ}や{足首|あしくび}がほぼ<span class="blank-slot" data-q="21"></span>になるよう{整|ととの}え、{体圧|たいあつ}を{分散|ぶんさん}する<span class="blank-slot" data-q="22"></span>を{敷|し}きます。
      </p>

      <button type="button" class="primary-btn" onclick="switchTab('tab-p3')">Part 3 の{問題|もんだい}へ{進|すす}む →</button>
    </div>
  </section>

  <!-- タブ4：Part 3（【23】〜【32】） -->
  <section id="tab-p3" class="tab-panel">
    <div class="card">
      <h2 class="card-title">Part 3：{休息|きゅうそく}・{睡眠|すいみん}と{自律|じりつ}に{向|む}けた{食事|しょくじ}（【23】〜【32】）</h2>
      <div class="part-toolbar">
        <button type="button" class="sub-action-btn" onclick="toggleHint('hint3')">● ヒントを{見|み}る</button>
        <button type="button" class="sub-action-btn check-btn" onclick="gradePart(3)">✓ {答|こた}え{合|あ}わせ</button>
      </div>
      <div id="hint3" class="hint-box">
        ・<strong>1{日|にち}のつながり</strong>：「{夜|よる}ぐっすり{眠|ねむ}る」→「{昼|ひる}にしっかり{目|め}が{覚|さ}める」→「{正|ただ}しい{姿勢|しせい}で{自分|じぶん}で{食|た}べる」。<br>
        ・<strong>{自律|じりつ}</strong>：{自分|じぶん}で{決|き}めて、{自分|じぶん}の{力|ちから}で{生活|せいかつ}しようとすること。
      </div>
      <div id="score3" class="score-box"></div>

      <p class="q-paragraph">
        {朝|あさ}に{太陽|たいよう}の{光|ひかり}を{浴|あ}びると<span class="blank-slot" data-q="23"></span>がリセットされ、{睡眠|すいみん}のリズムが{整|ととの}います。{夜|よる}に{身体|からだ}の{痛|いた}みや{緊張|きんちょう}で{眠|ねむ}れない{人|ひと}には、ピローなどで{身体|からだ}とベッドの{隙間|すきま}をうめて{安楽|あんらく}にする<span class="blank-slot" data-q="24"></span>を{行|おこな}います。
      </p>
      <p class="q-paragraph">
        {夜|よる}によく{眠|ねむ}れると、{昼間|ひるま}にベッドから{起|お}きてすごす<span class="blank-slot" data-q="25"></span>が{進|すす}みます。{食事|しょくじ}の{前|まえ}には、ぼんやりせずしっかり{目|め}が{覚|さ}めているか（<span class="blank-slot" data-q="26"></span>しているか）を{確認|かくにん}し、{食|た}べ{物|もの}が{気管|きかん}に{入|はい}る<span class="blank-slot" data-q="27"></span>を{防|ふせ}ぎます。
      </p>
      <p class="q-paragraph">
        {食事中|しょくじちゅう}は、{足|あし}の{裏|うら}が{床|ゆか}にしっかりつく<span class="blank-slot" data-q="28"></span>を{保|たも}つと{噛|か}む{力|ちから}が{出|で}やすくなります。また、<span class="blank-slot" data-q="29"></span>が{上|うえ}に{向|む}くとむせやすいため、{軽|かる}く{引|ひ}いた{姿勢|しせい}にします。
      </p>
      <p class="q-paragraph">
        {介護者|かいごしゃ}は{立|た}ったまま{上|うえ}から{介助|かいじょ}せず、{椅子|いす}に{座|すわ}って{利用者|りようしゃ}と{同|おな}じ<span class="blank-slot" data-q="30"></span>の{高|たか}さに{合|あ}わせます。{握|にぎ}りやすいスプーンなどの<span class="blank-slot" data-q="31"></span>を{活用|かつよう}し、「{自分|じぶん}で{食|た}べたい」という<span class="blank-slot" data-q="32"></span>を{支|ささ}えます。
      </p>

      <button type="button" class="primary-btn" onclick="switchTab('tab-p4')">Part 4 の{問題|もんだい}へ{進|すす}む →</button>
    </div>
  </section>

  <!-- タブ5：Part 4（【33】〜【40】＋声かけ） -->
  <section id="tab-p4" class="tab-panel">
    <div class="card">
      <h2 class="card-title">Part 4：{総合|そうごう}{事例|じれい}・{佐藤|さとう}さんの1{日|にち}を{支|ささ}える（【33】〜【40】）</h2>
      <div class="case-box">
        <strong>■ {事例|じれい}：{佐藤|さとう}さん（80{歳|さい}・{左|ひだり}{片麻痺|かたまひ}）</strong><br>
        {夜|よる}は{背中|せなか}が{痛|いた}くて{眠|ねむ}れず、{昼間|ひるま}もうとうとしています。{車|くるま}いすへ{移|うつ}るとき、{職員|しょくいん}に{抱|かか}えられるのが{申|もう}し{訳|わけ}なくて「ベッドのままでいい」と{遠慮|えんりょ}します。{食事|しょくじ}も{姿勢|しせい}がくずれ、{職員|しょくいん}に{全部|ぜんぶ}{食|た}べさせてもらうことが{増|ふ}えました。
      </div>

      <div class="part-toolbar">
        <button type="button" class="sub-action-btn" onclick="toggleHint('hint4')">● ヒントを{見|み}る</button>
        <button type="button" class="sub-action-btn check-btn" onclick="gradePart(4)">✓ {答|こた}え{合|あ}わせ</button>
      </div>
      <div id="hint4" class="hint-box">
        ・{佐藤|さとう}さんは<strong>{左|ひだり}{片麻痺|かたまひ}</strong>なので、{動|うご}かしやすい{健側|けんそく}は<strong>{右側|みぎがわ}</strong>です。<br>
        ・ボードで{横|よこ}に{移|うつ}るとき、{車|くるま}いすの{肘掛|ひじか}け（アームサポート）が{邪魔|じゃま}にならないよう{跳|は}ね{上|あ}げます。
      </div>
      <div id="score4" class="score-box"></div>

      <p class="q-paragraph">
        {佐藤|さとう}さんは「{睡眠|すいみん}{不足|ぶそく}→{移乗|いじょう}の{遠慮|えんりょ}→{食事|しょくじ}の{全介助化|ぜんかいじょか}」という<span class="blank-slot" data-q="33"></span>におちいっています。まず{車|くるま}いすは、{左|ひだり}{片麻痺|かたまひ}の{佐藤|さとう}さんの{健側|けんそく}である<span class="blank-slot" data-q="34"></span>に{置|お}きます。
      </p>
      <p class="q-paragraph">
        {車|くるま}いすの{肘掛|ひじか}けである<span class="blank-slot" data-q="35"></span>を{上|あ}げてスライディングボードを{渡|わた}すことで、{佐藤|さとう}さん{自身|じしん}の{右手|みぎて}・{右足|みぎあし}を{使|つか}って、{抱|かか}え{上|あ}げずに{移乗|いじょう}できます。
      </p>
      <p class="q-paragraph">
        {食事|しょくじ}ではお{皿|さら}の{下|した}に<span class="blank-slot" data-q="36"></span>を{敷|し}き、{右手|みぎて}ですくいやすくします。「{迷惑|めいわく}をかけたくない」という{佐藤|さとう}さんの<span class="blank-slot" data-q="37"></span>を{大切|たいせつ}にし、すぐ{手|て}を{出|だ}さずに{安全|あんぜん}を{確認|かくにん}しながら{待|ま}つ<span class="blank-slot" data-q="38"></span>を{行|おこな}います。
      </p>
      <p class="q-paragraph">
        {昼間|ひるま}に{起|お}きて{自分|じぶん}で{食|た}べると、{夜|よる}もぐっすり{眠|ねむ}れるようになり1{日|にち}の<span class="blank-slot" data-q="39"></span>が{整|ととの}います。これが{利用者|りようしゃ}の<span class="blank-slot" data-q="40"></span>を{守|まも}る{生活|せいかつ}{支援|しえん}です。
      </p>

      <div class="field-block">
        <label class="field-label" for="freeVoice">【まとめ】{遠慮|えんりょ}する{佐藤|さとう}さんへの「やさしい{声|こえ}かけ」（{自由|じゆう}{記述|きじゅつ}）</label>
        <div class="part-toolbar">
          <button type="button" class="sub-action-btn" onclick="insertSample(1)">＋ {声|こえ}かけ{例|れい}1を{入|い}れる</button>
          <button type="button" class="sub-action-btn" onclick="insertSample(2)">＋ {声|こえ}かけ{例|れい}2を{入|い}れる</button>
        </div>
        <textarea id="freeVoice" class="textarea-box" placeholder="ここに声かけや今日学んだことを書きます" oninput="handleTextMeta()"></textarea>
      </div>

      <button type="button" class="primary-btn" onclick="switchTab('tab-submit')">{提出|ていしゅつ}ページへ{進|すす}む →</button>
    </div>
  </section>

  <!-- タブ6：提出（TXT/CSV保存 ＋ テキストコピー ＋ Classroomリンク） -->
  <section id="tab-submit" class="tab-panel">
    <div class="card">
      <h2 class="card-title">{回答|かいとう}の{確認|かくにん}と Google Classroom {提出|ていしゅつ}</h2>

      <table class="summary-table">
        <tr>
          <th>クラス{名|めい}</th>
          <td id="sumCls" class="text-missing">{未選択|みせんたく}（{必須|ひっす}）</td>
        </tr>
        <tr>
          <th>{学籍|がくせき}{番号|ばんごう}</th>
          <td id="sumSid" class="text-missing">{未入力|みにゅうりょく}（{必須|ひっす}）</td>
        </tr>
        <tr>
          <th>{名前|なまえ}（ニックネーム）</th>
          <td id="sumName" class="text-missing">{未入力|みにゅうりょく}（{必須|ひっす}）</td>
        </tr>
        <tr>
          <th>グループ</th>
          <td id="sumGrp">{個人|こじん}ワーク</td>
        </tr>
        <tr>
          <th>{回答|かいとう}・{正解数|せいかいすう}</th>
          <td id="sumScore">0 / 40 {問|もん}</td>
        </tr>
      </table>

      <!-- 未入力エラー表示バナー -->
      <div id="validationBanner" class="error-banner">
        <div id="validationMsg"></div>
        <button type="button" class="jump-info-btn" onclick="jumpToMissingInfo()">← 「{基本|きほん}{情報|じょうほう}」タブにもどって{入力|にゅうりょく}する</button>
      </div>

      <!-- 完了メッセージバナー -->
      <div id="okBanner" class="ok-banner"></div>
    </div>

    <!-- 提出方法①：ファイル保存・共有（先頭選択肢：TXT保存、2番目：CSV保存） -->
    <div class="card">
      <h3 class="card-title">① ファイルで{保存|ほぞん}・{共有|きょうゆう}する（TXT / CSV）</h3>
      <p class="sub-note">{保存|ほぞん}するファイルの{種類|しゅるい}をえらんでから、{保存|ほぞん}ボタンを押してください。</p>

      <div class="field-block">
        <label class="field-label">{保存|ほぞん}{形式|けいしき}の{選択|せんたく}</label>
        <div class="choice-grid format-grid" id="fmtGrid">
          <button type="button" class="choice-btn selected" data-fmt="txt" onclick="selectFormat('txt')">TXT{保存|ほぞん}（.txt）</button>
          <button type="button" class="choice-btn" data-fmt="csv" onclick="selectFormat('csv')">CSV{保存|ほぞん}（.csv）</button>
        </div>
      </div>

      <button type="button" class="primary-btn" id="fileSaveBtn" onclick="exportFile(true)">■ TXTファイルを{保存|ほぞん}・{共有|きょうゆう}する</button>
      <button type="button" class="sub-action-btn" style="width:100%; margin-top:8px;" onclick="exportFile(false)">↓ {端末|たんまつ}へ{直接|ちょくせつ}ダウンロードする（PC・Android{用|よう}）</button>
    </div>

    <!-- 提出方法②：テキストをコピー（併設） -->
    <div class="card">
      <h3 class="card-title">② {提出用|ていしゅつよう}テキストをコピーする（{貼|は}り{付|つ}け{提出用|ていしゅつよう}）</h3>
      <p class="sub-note">テキストで{提出|ていしゅつ}する{場合|ばあい}は、{下|した}のボタンを押してコピーしてください。</p>
      <button type="button" class="secondary-btn" onclick="copyReportText()">■ {提出用|ていしゅつよう}テキストをワンタップでコピーする</button>
      <textarea id="reportPreview" class="textarea-box" style="margin-top:10px; min-height:130px;" readonly placeholder="クラス名・学籍番号・名前（ニックネーム）を入力すると、ここに提出用レポートが表示されます。"></textarea>
    </div>

    <!-- Google Classroom リンク -->
    <div class="card">
      <h3 class="card-title">③ Google Classroom を{開|ひら}いて{提出|ていしゅつ}する</h3>
      <p class="sub-note">{保存|ほぞん}したファイル（TXT / CSV）を{課題|かだい}に{添付|てんぷ}するか、コピーしたテキストを{貼|は}り{付|つ}けて「{提出|ていしゅつ}」してください。</p>
      <a href="__CLASSROOM_URL__" target="_blank" rel="noopener noreferrer" class="classroom-link-btn">Google Classroom を{開|ひら}く ↗</a>
    </div>
  </section>
</div>

<!-- 画面下からスライドする語群選択シート -->
<div id="sheetBackdrop" class="sheet-backdrop" onclick="closeWordSheet()"></div>
<div id="wordSheet" class="word-sheet">
  <div class="sheet-header">
    <div class="sheet-title" id="sheetTitle">【1】に{入|はい}る{言葉|ことば}</div>
    <button type="button" class="sheet-close-btn" onclick="closeWordSheet()">× {閉|と}じる</button>
  </div>
  <div id="wordGrid" class="word-grid"></div>
  <button type="button" class="sub-action-btn" style="width:100%;" onclick="clearCurrentBlank()">{空欄|くうらん}にもどす（クリア）</button>
</div>

<script>
const STORAGE_KEY = "care_transfer_fill_v4";

// 全40問の正解データ（HTMLルビ付きラベルとプレーンテキスト）
const QUESTIONS = {
  1:  { part: 1, plain: "支持基底面", html: "{支持|しじ}{基底|きてい}{面|めん}" },
  2:  { part: 1, plain: "重心", html: "{重心|じゅうしん}" },
  3:  { part: 1, plain: "摩擦", html: "{摩擦|まさつ}" },
  4:  { part: 1, plain: "ねじれ（トルク）", html: "ねじれ（トルク）" },
  5:  { part: 1, plain: "健側", html: "{健側|けんそく}" },
  6:  { part: 1, plain: "患側", html: "{患側|かんそく}" },
  7:  { part: 1, plain: "残存機能", html: "{残存|ざんぞん}{機能|きのう}" },
  8:  { part: 1, plain: "足底", html: "{足底|そくてい}" },
  9:  { part: 1, plain: "前かがみ（おじぎ）", html: "{前|まえ}かがみ（おじぎ）" },
  10: { part: 1, plain: "同意", html: "{同意|どうい}" },

  11: { part: 2, plain: "スライディングシート", html: "スライディングシート" },
  12: { part: 2, plain: "スライディングボード", html: "スライディングボード" },
  13: { part: 2, plain: "回転盤", html: "{回転盤|かいてんばん}" },
  14: { part: 2, plain: "介護用リフト", html: "{介護用|かいごよう}リフト" },
  15: { part: 2, plain: "ブレーキ", html: "ブレーキ" },
  16: { part: 2, plain: "フットサポート", html: "フットサポート" },
  17: { part: 2, plain: "20〜30度", html: "20〜30{度|ど}" },
  18: { part: 2, plain: "仙骨座り", html: "{仙骨|せんこつ}{座|ずわ}り" },
  19: { part: 2, plain: "褥瘡", html: "{褥瘡|じょくそう}" },
  20: { part: 2, plain: "背抜き", html: "{背抜|せぬ}き" },
  21: { part: 2, plain: "90度", html: "90{度|ど}" },
  22: { part: 2, plain: "クッション", html: "クッション" },

  23: { part: 3, plain: "体内時計", html: "{体内|たいない}{時計|どけい}" },
  24: { part: 3, plain: "ポジショニング", html: "ポジショニング" },
  25: { part: 3, plain: "離床", html: "{離床|りしょう}" },
  26: { part: 3, plain: "覚醒", html: "{覚醒|かくせい}" },
  27: { part: 3, plain: "誤嚥", html: "{誤嚥|ごえん}" },
  28: { part: 3, plain: "足底接地", html: "{足底|そくてい}{接地|せっち}" },
  29: { part: 3, plain: "顎", html: "{顎|あご}" },
  30: { part: 3, plain: "目線", html: "{目線|めせん}" },
  31: { part: 3, plain: "自助具", html: "{自助具|じじょぐ}" },
  32: { part: 3, plain: "自律", html: "{自律|じりつ}" },

  33: { part: 4, plain: "悪循環", html: "{悪循環|あくじゅんかん}" },
  34: { part: 4, plain: "右側", html: "{右側|みぎがわ}" },
  35: { part: 4, plain: "アームサポート", html: "アームサポート" },
  36: { part: 4, plain: "滑り止めマット", html: "{滑|すべ}り{止|ど}めマット" },
  37: { part: 4, plain: "自尊心", html: "{自尊心|じそんしん}" },
  38: { part: 4, plain: "見守り", html: "{見守|みまも}り" },
  39: { part: 4, plain: "生活リズム", html: "{生活|せいかつ}リズム" },
  40: { part: 4, plain: "尊厳", html: "{尊厳|そんげん}" }
};

// パートごとの表示順（答え順にならないようシャッフル配置）
const PART_CHOICES = {
  1: [5, 1, 8, 3, 10, 2, 6, 9, 4, 7],
  2: [15, 11, 20, 17, 12, 22, 18, 14, 21, 16, 13, 19],
  3: [27, 23, 30, 25, 32, 24, 28, 31, 26, 29],
  4: [36, 33, 40, 35, 38, 34, 39, 37]
};

// 初期状態：クラス名は未選択("")、グループは"個人ワーク"、保存形式は先頭の"txt"
let state = {
  cls: "",
  sid: "",
  name: "",
  grp: "個人ワーク",
  fmt: "txt",
  answers: {},
  freeVoice: "",
  gradedParts: {}
};

let activeQuestionNum = null;

function getPartLabel(partNum) {
  return `Part ${partNum}`;
}

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      state.cls = typeof parsed.cls === "string" ? parsed.cls : "";
      state.sid = typeof parsed.sid === "string" ? parsed.sid : "";
      state.name = typeof parsed.name === "string" ? parsed.name : "";
      state.grp = parsed.grp || "個人ワーク";
      state.fmt = parsed.fmt === "csv" ? "csv" : "txt";
      state.answers = parsed.answers || {};
      state.freeVoice = typeof parsed.freeVoice === "string" ? parsed.freeVoice : "";
    }
  } catch (e) {}
}

function saveState() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch (e) {}
}

function initUI() {
  loadState();

  document.getElementById("inputSid").value = state.sid;
  document.getElementById("inputName").value = state.name;
  document.getElementById("freeVoice").value = state.freeVoice;

  updateClassButtons();
  updateGroupButtons();
  updateFormatButtons();
  renderAllBlanks();
  updateSummaryAndProgress();
}

function switchTab(tabId) {
  document.querySelectorAll(".tab-panel").forEach(el => el.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach(el => el.classList.remove("active"));
  document.getElementById(tabId).classList.add("active");
  const btn = document.querySelector(`.tab-btn[data-tab="${tabId}"]`);
  if (btn) btn.classList.add("active");
  if (tabId === "tab-submit") {
    hideBanners();
    updateSummaryAndProgress();
  }
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function selectClass(val) {
  state.cls = val;
  document.getElementById("block-cls").classList.remove("missing-error");
  saveState();
  updateClassButtons();
  updateSummaryAndProgress();
}

function updateClassButtons() {
  document.querySelectorAll("#clsGrid .choice-btn").forEach(btn => {
    btn.classList.toggle("selected", btn.getAttribute("data-val") === state.cls);
  });
}

function selectGroup(val) {
  state.grp = val;
  saveState();
  updateGroupButtons();
  updateSummaryAndProgress();
}

function updateGroupButtons() {
  document.querySelectorAll("#grpGrid .choice-btn").forEach(btn => {
    btn.classList.toggle("selected", btn.getAttribute("data-val") === state.grp);
  });
}

function selectFormat(fmt) {
  state.fmt = fmt === "csv" ? "csv" : "txt";
  saveState();
  updateFormatButtons();
}

function updateFormatButtons() {
  document.querySelectorAll("#fmtGrid .choice-btn").forEach(btn => {
    btn.classList.toggle("selected", btn.getAttribute("data-fmt") === state.fmt);
  });
  const saveBtn = document.getElementById("fileSaveBtn");
  if (state.fmt === "txt") {
    saveBtn.innerHTML = "■ TXTファイルを{保存|ほぞん}・{共有|きょうゆう}する";
  } else {
    saveBtn.innerHTML = "■ CSVファイルを{保存|ほぞん}・{共有|きょうゆう}する";
  }
}

function handleTextMeta() {
  state.sid = document.getElementById("inputSid").value.trim();
  state.name = document.getElementById("inputName").value.trim();
  state.freeVoice = document.getElementById("freeVoice").value;

  if (state.sid) document.getElementById("block-sid").classList.remove("missing-error");
  if (state.name) document.getElementById("block-name").classList.remove("missing-error");

  saveState();
  updateSummaryAndProgress();
}

function renderAllBlanks() {
  document.querySelectorAll(".blank-slot").forEach(slot => {
    const qNum = parseInt(slot.getAttribute("data-q"), 10);
    const chosenId = state.answers[qNum];
    const part = QUESTIONS[qNum].part;
    const isGraded = !!state.gradedParts[part];

    let cls = "blank-btn";
    let inner = `【${qNum}】タップ`;
    if (chosenId && QUESTIONS[chosenId]) {
      inner = `【${qNum}】` + QUESTIONS[chosenId].html;
      cls += " filled";
      if (isGraded) {
        cls += (parseInt(chosenId, 10) === qNum) ? " correct" : " wrong";
      }
    } else if (isGraded) {
      cls += " wrong";
    }
    slot.innerHTML = `<button type="button" class="${cls}" onclick="openWordSheet(${qNum})">${inner}</button>`;
  });
}

function openWordSheet(qNum) {
  activeQuestionNum = qNum;
  const part = QUESTIONS[qNum].part;
  const optionIds = PART_CHOICES[part];
  const currentChosen = parseInt(state.answers[qNum] || 0, 10);

  document.getElementById("sheetTitle").innerHTML = `【${qNum}】（${getPartLabel(part)}）に{入|はい}る{言葉|ことば}`;
  const grid = document.getElementById("wordGrid");
  grid.innerHTML = optionIds.map(id => {
    const activeCls = (id === currentChosen) ? "word-option-btn active-word" : "word-option-btn";
    return `<button type="button" class="${activeCls}" onclick="chooseWord(${id})">${QUESTIONS[id].html}</button>`;
  }).join("");

  document.getElementById("sheetBackdrop").classList.add("open");
  document.getElementById("wordSheet").classList.add("open");
}

function closeWordSheet() {
  document.getElementById("sheetBackdrop").classList.remove("open");
  document.getElementById("wordSheet").classList.remove("open");
  activeQuestionNum = null;
}

function chooseWord(choiceId) {
  if (!activeQuestionNum) return;
  const part = QUESTIONS[activeQuestionNum].part;
  state.answers[activeQuestionNum] = choiceId;
  saveState();
  renderAllBlanks();
  if (state.gradedParts[part]) {
    gradePart(part, true);
  }
  updateSummaryAndProgress();
  closeWordSheet();
}

function clearCurrentBlank() {
  if (!activeQuestionNum) return;
  delete state.answers[activeQuestionNum];
  saveState();
  renderAllBlanks();
  updateSummaryAndProgress();
  closeWordSheet();
}

function toggleHint(id) {
  document.getElementById(id).classList.toggle("open");
}

function gradePart(part, silent) {
  state.gradedParts[part] = true;
  const ids = Object.keys(QUESTIONS).map(Number).filter(n => QUESTIONS[n].part === part);
  let correct = 0;
  ids.forEach(n => {
    if (parseInt(state.answers[n] || 0, 10) === n) correct++;
  });
  renderAllBlanks();
  const box = document.getElementById("score" + part);
  box.innerHTML = `${getPartLabel(part)} {採点|さいてん}{結果|けっか}：${ids.length} {問中|もんちゅう} <strong>${correct} {問|もん}{正解|せいかい}</strong>！（{赤|あか}い{枠|わく}をタップすると{直|なお}せます）`;
  box.classList.add("open");
  updateSummaryAndProgress();
}

function insertSample(num) {
  const box = document.getElementById("freeVoice");
  const s1 = "佐藤さん、このボードを使うと抱え上げなくても、佐藤さんの右手と右足の力で安全に車いすへ移れますよ。一緒にやってみませんか？";
  const s2 = "職員に遠慮しなくて大丈夫ですよ。ボードを使って車いすに座り、食堂で温かいごはんを自分のペースで食べましょう。";
  box.value = (num === 1) ? s1 : s2;
  handleTextMeta();
}

function getScoreStats() {
  let answered = 0;
  let correct = 0;
  for (let i = 1; i <= 40; i++) {
    const cid = parseInt(state.answers[i] || 0, 10);
    if (cid && QUESTIONS[cid]) {
      answered++;
      if (cid === i) correct++;
    }
  }
  return { answered, correct };
}

function getGroupRubyHtml(grp) {
  if (grp === "個人ワーク") return "{個人|こじん}ワーク";
  const m = grp.match(/^([1-6])班$/);
  if (m) return `${m[1]}{班|はん}`;
  return grp;
}

function updateSummaryAndProgress() {
  const stats = getScoreStats();
  document.getElementById("progressPill").innerHTML = `{回答|かいとう} ${stats.answered} / 40`;

  const elCls = document.getElementById("sumCls");
  if (state.cls) {
    elCls.textContent = state.cls;
    elCls.classList.remove("text-missing");
  } else {
    elCls.innerHTML = "{未選択|みせんたく}（{必須|ひっす}）";
    elCls.classList.add("text-missing");
  }

  const elSid = document.getElementById("sumSid");
  if (state.sid) {
    elSid.textContent = state.sid;
    elSid.classList.remove("text-missing");
  } else {
    elSid.innerHTML = "{未入力|みにゅうりょく}（{必須|ひっす}）";
    elSid.classList.add("text-missing");
  }

  const elName = document.getElementById("sumName");
  if (state.name) {
    elName.textContent = state.name;
    elName.classList.remove("text-missing");
  } else {
    elName.innerHTML = "{未入力|みにゅうりょく}（{必須|ひっす}）";
    elName.classList.add("text-missing");
  }

  document.getElementById("sumGrp").innerHTML = getGroupRubyHtml(state.grp);
  document.getElementById("sumScore").innerHTML = `{回答|かいとう} ${stats.answered} / 40 {問|もん}（{正解|せいかい} ${stats.correct} {問|もん}）`;

  const preview = document.getElementById("reportPreview");
  if (state.cls && state.sid && state.name) {
    preview.value = buildPlainTextReport();
  } else {
    preview.value = "";
  }
}

function hideBanners() {
  document.getElementById("validationBanner").classList.remove("open");
  document.getElementById("okBanner").classList.remove("open");
}

// 必須入力チェック（未入力時は警告を表示してコピー・保存を停止）
function validateRequiredFields() {
  hideBanners();
  const missingHtml = [];

  const bCls = document.getElementById("block-cls");
  const bSid = document.getElementById("block-sid");
  const bName = document.getElementById("block-name");
  bCls.classList.remove("missing-error");
  bSid.classList.remove("missing-error");
  bName.classList.remove("missing-error");

  if (!state.cls) {
    missingHtml.push("「クラス{名|めい}」");
    bCls.classList.add("missing-error");
  }
  if (!state.sid) {
    missingHtml.push("「{学籍|がくせき}{番号|ばんごう}」");
    bSid.classList.add("missing-error");
  }
  if (!state.name) {
    missingHtml.push("「{名前|なまえ}（ニックネーム）」");
    bName.classList.add("missing-error");
  }

  if (missingHtml.length > 0) {
    const banner = document.getElementById("validationBanner");
    document.getElementById("validationMsg").innerHTML =
      `<strong>▲ 【{入力|にゅうりょく}{必須|ひっす}エラー】</strong><br>` +
      missingHtml.join("・") +
      ` が{未入力|みにゅうりょく}（{未選択|みせんたく}）のため、コピーやファイル{保存|ほぞん}を{停止|ていし}しました。{先|さき}に「{基本|きほん}{情報|じょうほう}」タブで{入力|にゅうりょく}してください。`;
    banner.classList.add("open");
    banner.scrollIntoView({ behavior: "smooth", block: "center" });
    return false;
  }
  return true;
}

function jumpToMissingInfo() {
  switchTab("tab-info");
}

function getTimestampStr() {
  const d = new Date();
  const pad = n => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

function getSafeFilename(ext) {
  const safe = s => String(s).replace(/[\\/:*?"<>|\s]+/g, "_");
  return `生活支援技術_移乗ワーク_${safe(state.cls)}_${safe(state.sid)}_${safe(state.name)}.${ext}`;
}

function buildPlainTextReport() {
  const stats = getScoreStats();
  const lines = [];
  lines.push("========================================");
  lines.push("生活支援技術 移乗・睡眠・食事 穴埋めワーク");
  lines.push("========================================");
  lines.push(`提出日時：${getTimestampStr()}`);
  lines.push(`クラス名：${state.cls}`);
  lines.push(`学籍番号：${state.sid}`);
  lines.push(`名前（ニックネーム）：${state.name}`);
  lines.push(`グループ：${state.grp}`);
  lines.push(`回答数：${stats.answered} / 40問`);
  lines.push(`正解数：${stats.correct} / 40問`);
  lines.push("----------------------------------------");
  let currentPart = 0;
  for (let i = 1; i <= 40; i++) {
    if (QUESTIONS[i].part !== currentPart) {
      currentPart = QUESTIONS[i].part;
      lines.push(`[${getPartLabel(currentPart)}]`);
    }
    const cid = parseInt(state.answers[i] || 0, 10);
    const ansText = (cid && QUESTIONS[cid]) ? QUESTIONS[cid].plain : "（未回答）";
    const judge = (cid === i) ? "○" : "×";
    lines.push(`【${String(i).padStart(2, "0")}】 ${judge} 回答：${ansText} （正解：${QUESTIONS[i].plain}）`);
  }
  lines.push("----------------------------------------");
  lines.push("【佐藤さんへのやさしい声かけ・まとめ】");
  lines.push(state.freeVoice ? state.freeVoice.trim() : "（未記入）");
  lines.push("========================================");
  return lines.join("\n");
}

function csvEscape(val) {
  const s = String(val ?? "");
  return `"${s.replace(/"/g, '""')}"`;
}

function buildCsvReport() {
  const stats = getScoreStats();
  const ts = getTimestampStr();
  const rows = [];
  rows.push([
    "提出日時", "クラス名", "学籍番号", "名前_ニックネーム", "グループ",
    "問題番号", "パート", "学生の回答", "正解", "判定", "合計正解数"
  ].map(csvEscape).join(","));

  for (let i = 1; i <= 40; i++) {
    const cid = parseInt(state.answers[i] || 0, 10);
    const ansText = (cid && QUESTIONS[cid]) ? QUESTIONS[cid].plain : "";
    const judge = (cid === i) ? 1 : 0;
    const partLabel = getPartLabel(QUESTIONS[i].part);
    rows.push([
      ts, state.cls, state.sid, state.name, state.grp,
      i, partLabel, ansText, QUESTIONS[i].plain, judge, stats.correct
    ].map(csvEscape).join(","));
  }

  rows.push([
    ts, state.cls, state.sid, state.name, state.grp,
    "声かけ_まとめ", "Part 4", (state.freeVoice || "").trim(), "", "", stats.correct
  ].map(csvEscape).join(","));

  // Excel文字化け防止のためUTF-8 BOMを先頭に付与
  return "\uFEFF" + rows.join("\r\n");
}

function showSuccessMessage(htmlMsg) {
  const ok = document.getElementById("okBanner");
  ok.innerHTML = htmlMsg;
  ok.classList.add("open");
  ok.scrollIntoView({ behavior: "smooth", block: "center" });
}

async function exportFile(preferShare) {
  if (!validateRequiredFields()) return;

  const isTxt = (state.fmt === "txt");
  const ext = isTxt ? "txt" : "csv";
  const mime = isTxt ? "text/plain;charset=utf-8" : "text/csv;charset=utf-8";
  const content = isTxt ? buildPlainTextReport() : buildCsvReport();
  const filename = getSafeFilename(ext);

  document.getElementById("reportPreview").value = buildPlainTextReport();

  // iPhone / Android の共有シート（Web Share API）試行
  if (preferShare && navigator.canShare && window.File) {
    try {
      const fileObj = new File([content], filename, { type: mime });
      if (navigator.canShare({ files: [fileObj] })) {
        await navigator.share({
          title: filename,
          files: [fileObj]
        });
        showSuccessMessage(`✓ ${ext.toUpperCase()}ファイルを{共有|きょうゆう}・{保存|ほぞん}しました！{下|した}のボタンから Google Classroom を{開|ひら}いて{提出|ていしゅつ}してください。`);
        return;
      }
    } catch (err) {
      if (err && err.name === "AbortError") return;
    }
  }

  // 直接ファイルダウンロード
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 3000);

  showSuccessMessage(`✓ ${ext.toUpperCase()}ファイルを{保存|ほぞん}しました！{下|した}のボタンから Google Classroom を{開|ひら}いてファイルを{添付|てんぷ}・{提出|ていしゅつ}してください。`);
}

async function copyReportText() {
  if (!validateRequiredFields()) return;

  const text = buildPlainTextReport();
  const preview = document.getElementById("reportPreview");
  preview.value = text;

  let copied = false;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    try {
      await navigator.clipboard.writeText(text);
      copied = true;
    } catch (e) {}
  }

  if (!copied) {
    preview.focus();
    preview.select();
    preview.setSelectionRange(0, text.length);
    try {
      copied = document.execCommand("copy");
    } catch (e) {}
  }

  showSuccessMessage("✓ {提出用|ていしゅつよう}テキストをコピーしました！{下|した}のボタンから Google Classroom を{開|ひら}いて{貼|は}り{付|つ}け・{提出|ていしゅつ}してください。");
}

function resetAllData() {
  try {
    localStorage.removeItem(STORAGE_KEY);
  } catch (e) {}
  state = {
    cls: "",
    sid: "",
    name: "",
    grp: "個人ワーク",
    fmt: "txt",
    answers: {},
    freeVoice: "",
    gradedParts: {}
  };
  document.getElementById("inputSid").value = "";
  document.getElementById("inputName").value = "";
  document.getElementById("freeVoice").value = "";
  document.querySelectorAll(".score-box").forEach(b => b.classList.remove("open"));
  hideBanners();
  updateClassButtons();
  updateGroupButtons();
  updateFormatButtons();
  renderAllBlanks();
  updateSummaryAndProgress();
}

document.addEventListener("DOMContentLoaded", initUI);
</script>
</body>
</html>
"""

final_html = apply_ruby(RAW_HTML_TEMPLATE).replace("__CLASSROOM_URL__", CLASSROOM_URL)

components.html(final_html, height=920, scrolling=True)