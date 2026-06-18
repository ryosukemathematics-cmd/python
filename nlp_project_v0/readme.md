v0: 2026/06/18 授業後
これから作るプログラムファイル →

preprocess_data.py:
  "data.txt" から "processed_data.txt" を作成する．
  文を単語ごとに分ける（ライブラリ janome を使う予定）．

load_input_data.py:
  "processed_data.txt" を読み込んで，
  配列 sentence_arrays を返す．

load_dictionary_1.py / load_dictionary_2.py:
  "dictionary1.txt" "dictionary2.txt" を読み込んで，
  dict を返す． # {(key)単語: (value)p/n/e}

count_statistics.py:
  それぞれの文に対して，辞書から単語の極性を推測する．
  結果を配列の形 [p, n, e, ...] にする？

predict_polarity.py:
  count_statistics.py の結果を参照して，文の極性を参照する．

manage_output.py:
  出力を管理するモジュール．

（load_input_data.py と manage_output.py は1人で担当した方がいいかもしれません．）

ユニットテストに関してまだ話し合う必要あります．