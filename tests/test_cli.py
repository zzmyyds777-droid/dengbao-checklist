from dengbao_checklist.cli import render_csv, render_markdown
from dengbao_checklist.data import ITEMS

def test_items_unique():
    codes=[i[0] for i in ITEMS]
    assert len(codes)==len(set(codes)) and len(codes)>=60

def test_markdown_contains_all():
    md=render_markdown("校园教务系统")
    assert "校园教务系统" in md
    for code,_,_,_ in ITEMS: assert code in md

def test_csv_rows():
    lines=render_csv().strip().splitlines()
    assert len(lines)==len(ITEMS)+1
