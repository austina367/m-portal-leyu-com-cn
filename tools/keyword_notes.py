from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    """代表一条关键词笔记的数据类"""
    keyword: str
    url: str
    note: str = ""
    created_at: Optional[datetime] = None
    tags: List[str] = field(default_factory=list)

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def formatted_brief(self) -> str:
        """返回简短的格式化字符串"""
        tag_str = " ".join(f"#{t}" for t in self.tags) if self.tags else ""
        return f"[{self.keyword}] {self.url} {tag_str}"

    def formatted_full(self) -> str:
        """返回完整的格式化输出"""
        lines = [
            f"关键词：{self.keyword}",
            f"链接：  {self.url}",
            f"时间：  {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}",
        ]
        if self.note:
            lines.append(f"备注：  {self.note}")
        if self.tags:
            lines.append(f"标签：  {' '.join(f'#{t}' for t in self.tags)}")
        return "\n".join(lines)


@dataclass
class KeywordNotesCollection:
    """关键词笔记集合"""
    notes: List[KeywordNote] = field(default_factory=list)

    def add(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if keyword in n.keyword]

    def display_all(self) -> None:
        if not self.notes:
            print("暂无笔记。")
            return
        for i, note in enumerate(self.notes, 1):
            print(f"--- 笔记 {i} ---")
            print(note.formatted_full())
            print()

    def export_to_text(self) -> str:
        lines: List[str] = []
        for i, note in enumerate(self.notes, 1):
            lines.append(f"= 笔记 {i} =")
            lines.append(note.formatted_full())
            lines.append("")
        return "\n".join(lines)


def main() -> None:
    """演示 dataclass 的使用"""
    collection = KeywordNotesCollection()

    # 创建几条示例笔记
    note1 = KeywordNote(
        keyword="乐鱼体育",
        url="https://m-portal-leyu.com.cn",
        note="体育赛事资讯与直播平台",
        tags=["体育", "直播", "资讯"],
    )
    note2 = KeywordNote(
        keyword="乐鱼体育",
        url="https://m-portal-leyu.com.cn/about",
        note="平台介绍页面",
        tags=["介绍"],
    )
    note3 = KeywordNote(
        keyword="篮球",
        url="https://m-portal-leyu.com.cn/basketball",
        note="篮球赛事专题",
        tags=["篮球", "NBA"],
    )

    collection.add(note1)
    collection.add(note2)
    collection.add(note3)

    print("所有笔记：")
    collection.display_all()

    print("查找包含'乐鱼体育'的笔记：")
    results = collection.find_by_keyword("乐鱼体育")
    for r in results:
        print(r.formatted_brief())

    print("\n导出文本：")
    print(collection.export_to_text())


if __name__ == "__main__":
    main()