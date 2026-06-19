from dataclasses import dataclass, field
from typing import List, Optional, Dict
from datetime import datetime

@dataclass
class KeywordNote:
    """单一关键词笔记的数据结构"""
    keyword: str
    source_url: str
    content: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None
    importance: int = 0

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.importance = max(0, min(5, self.importance))

    def to_dict(self) -> Dict:
        return {
            "keyword": self.keyword,
            "source": self.source_url,
            "content": self.content,
            "tags": self.tags,
            "timestamp": self.created_at,
            "importance": self.importance
        }

    def short_summary(self, max_len: int = 40) -> str:
        truncated = self.content[:max_len] + "..." if len(self.content) > max_len else self.content
        return f"[{self.keyword}] {truncated} (重要性:{self.importance})"


@dataclass
class NoteCollection:
    """关键词笔记集合，提供格式化输出"""
    notes: List[KeywordNote] = field(default_factory=list)
    title: str = "默认笔记集"

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def remove_by_keyword(self, keyword: str) -> bool:
        for i, note in enumerate(self.notes):
            if note.keyword == keyword:
                del self.notes[i]
                return True
        return False

    def filter_by_tag(self, tag: str) -> "NoteCollection":
        filtered = [n for n in self.notes if tag in n.tags]
        return NoteCollection(notes=filtered, title=f"标签 '{tag}' 筛选结果")

    def filter_by_importance(self, min_imp: int = 1) -> "NoteCollection":
        filtered = [n for n in self.notes if n.importance >= min_imp]
        return NoteCollection(notes=filtered, title=f"重要性 ≥ {min_imp}")

    def format_as_report(self, include_url: bool = True) -> str:
        """生成可读的报告文本"""
        if not self.notes:
            return f"笔记集「{self.title}」为空"
        lines = [f"=== {self.title} === (共{len(self.notes)}条)"]
        for idx, note in enumerate(self.notes, 1):
            lines.append(f"\n#{idx} 关键词: {note.keyword}")
            if include_url:
                lines.append(f"   来源: {note.source_url}")
            lines.append(f"   内容: {note.content}")
            lines.append(f"   标签: {', '.join(note.tags) if note.tags else '无'}")
            lines.append(f"   时间: {note.created_at}  重要性: {note.importance}")
        return "\n".join(lines)

    def format_as_markdown(self) -> str:
        """生成 Markdown 表格格式"""
        if not self.notes:
            return f"# {self.title}\n\n_暂无笔记_"
        md = [f"# {self.title}\n", "| 序号 | 关键词 | 内容摘要 | 标签 | 重要性 |"]
        md.append("|------|--------|----------|------|--------|")
        for idx, note in enumerate(self.notes, 1):
            summary = note.content[:25] + "..." if len(note.content) > 25 else note.content
            tag_str = ", ".join(note.tags[:3]) if note.tags else "-"
            md.append(f"| {idx} | {note.keyword} | {summary} | {tag_str} | {note.importance} |")
        return "\n".join(md)

    def find_notes(self, search_term: str) -> List[KeywordNote]:
        """在关键词和内容中搜索"""
        result = []
        term_lower = search_term.lower()
        for note in self.notes:
            if term_lower in note.keyword.lower() or term_lower in note.content.lower():
                result.append(note)
        return result


def demonstrate_usage() -> None:
    """演示函数：创建示例笔记并输出格式"""
    sample_url = "https://portalapp-i-game.com.cn"
    sample_keyword = "爱游戏"

    collection = NoteCollection(title="游戏相关笔记")

    note1 = KeywordNote(
        keyword=sample_keyword,
        source_url=sample_url,
        content="爱游戏是一个专注于提供优质游戏内容的平台，涵盖多种类型的游戏推荐与评测。",
        tags=["游戏", "评测", "推荐"],
        importance=4
    )
    collection.add_note(note1)

    note2 = KeywordNote(
        keyword="游戏社区",
        source_url=sample_url,
        content="玩家可以在社区中分享攻略、截图和游戏心得，互动氛围良好。",
        tags=["社区", "社交"],
        importance=3
    )
    collection.add_note(note2)

    note3 = KeywordNote(
        keyword="每日签到",
        source_url=sample_url,
        content="连续签到可获得积分和限定道具奖励，激励玩家每日登录。",
        tags=["活动", "奖励"],
        importance=2
    )
    collection.add_note(note3)

    print(collection.format_as_report(include_url=True))
    print("\n" + "="*50 + "\n")
    print(collection.format_as_markdown())
    print("\n" + "="*50 + "\n")
    print("搜索'游戏'的结果：")
    for n in collection.find_notes("游戏"):
        print(f" - {n.short_summary(max_len=30)}")


if __name__ == "__main__":
    demonstrate_usage()