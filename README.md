# dengbao-checklist

等保 2.0 二级通用要求自查清单生成器。把十大安全域的控制主题整理成可填写的自查表，适合系统运营者在正式等级测评前做内部摸底。

> 本工具为主题级自查辅助，不包含标准原文，不能替代有资质机构的正式等级测评。

## 安装

```bash
pip install dengbao-checklist
# 或从源码运行
git clone https://github.com/zzmyyds777-droid/dengbao-checklist.git
cd dengbao-checklist
python -m dengbao_checklist generate --help
```

## 使用

生成 Markdown 自查清单：

```bash
dengbao-checklist generate --system 校园教务系统 -o checklist.md
```

生成 CSV（可用 Excel 打开填写判定）：

```bash
dengbao-checklist generate --format csv -o checklist.csv
```

填完判定列（符合 / 部分符合 / 不符合 / 不适用）后统计符合率：

```bash
dengbao-checklist summary checklist.csv
```

## 覆盖范围

安全物理环境、安全通信网络、安全区域边界、安全计算环境、安全管理中心、安全管理制度、安全管理机构、安全管理人员、安全建设管理、安全运维管理，共 60+ 项自查要点。

## 开发

```bash
python -m pytest tests/
```

## License

MIT
