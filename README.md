# A183452：五列三邻居构型

**Chain.Ren · 独立研究** · 2026-11-27

证明 [OEIS A183452](https://oeis.org/A183452) 中 R. J. Mathar 提出的 30 次有理生成函数。棋盘宽度固定为 5，高度任意；每个被选格必须恰有三个被选的国王邻居。

[完整证明与系数](PROOF.md) · [公开版本](https://github.com/Asakitan/oeis-a183452/releases/tag/proof-v1.0.0) · [引用](CITATION.cff) · [项目状态](STATUS.md)

复算：在仓库根目录用 Python 3.10+ 执行 `python -B verify.py`。有限转移矩阵给出次数上界，整数核验覆盖该上界所需的每个系数。
