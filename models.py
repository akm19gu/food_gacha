# メニューの型。
# app.py の中で定義すると、Streamlit が同時に複数の人の画面を動かしたときに
# セッションごとに別の型として作り直され、st.cache_data の保存（pickle）が失敗する。
# 別のモジュールに置けば、どのセッションでも同じ型になる。
from dataclasses import dataclass
from typing import List


@dataclass
class RoleOption:
    groups: List[str]
    weight: float = 1.0


@dataclass
class MenuItem:
    id: int
    name: str
    genre: str
    difficulty: int
    role_options: List[RoleOption]
