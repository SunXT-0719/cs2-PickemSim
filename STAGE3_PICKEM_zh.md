# 新加坡 Major 第三阶段 Pick’Em 参考

第三阶段首场定于 2026 年 12 月 2 日北京时间 12:00。五轮瑞士轮全部打 BO3，提交前请看游戏内倒计时。[PGL 官方赛程](https://www.pglesports.com/cs2/pgl-major-singapore-2026/)

| 栏位 | 建议填写 |
| --- | --- |
| 3–0 | **FURIA、Vitality** |
| 3–1 / 3–2 | **MOUZ、Spirit、Aurora、BB TEAM、Falcons、NAVI** |
| 0–3 | **Astralis、100 Thieves** |

这张卡在 100,000 次独立模拟中有 **55.7%** 至少猜对五格，平均 **4.72 / 10**。普通晋级队必须恰好打成 3–1 或 3–2 才得分。

FURIA 在 11 月香港 BLAST Rivals 连胜 Legacy、Vitality、Falcons，决赛又以 3–0 击败 Spirit。三阶段首轮对 NiP，我愿意把第一个全胜格给这支已经在系列赛里连续赢过强队的队伍。[HLTV 近期赛果](https://www.hltv.org/team/8297/furia)

## 最接近的两个选择

- **Vitality 和 MOUZ 怎么分？** 第二格把 Vitality 放 3–0、MOUZ 放普通晋级，整卡过线率是 55.7%。虽然 MOUZ 自己的全胜率更高（33.6%，Vitality 为 31.3%），两队互换后，整卡过线率是 55.3%。这两个填法很接近。
- **最后一个晋级格给 NAVI 还是 FUT？** NAVI 首轮打 Legacy，FUT 首轮打 MOUZ。模型给两队的普通晋级率分别是 43.5%、42.1%。单换成 FUT，整卡过线率为 55.4%。若更看重 FUT 在二阶段的 3–0，可以换这一格。[PGL 二阶段赛果](https://news.pglesports.com/api/groupStageEndpoint?stage=2) · [PGL 三阶段赛程](https://news.pglesports.com/api/groupStageEndpoint?stage=3)

两个 0–3 位置中，100 Thieves 首轮对 Falcons，Astralis 首轮对 Spirit。模型给两队的三连败率分别是 37.9%、37.0%，下一位 NiP 为 28.3%。

## 十六队的模拟结果

| 队伍 | 任意战绩晋级 | 3–0 | 3–1 / 3–2 | 0–3 |
| --- | ---: | ---: | ---: | ---: |
| FURIA | 92.7% | 45.4% | 47.3% | 0.5% |
| MOUZ | 88.9% | 33.6% | 55.3% | 1.2% |
| Vitality | 85.2% | 31.3% | 53.8% | 1.1% |
| Spirit | 84.4% | 26.8% | 57.7% | 1.1% |
| Aurora | 71.4% | 17.0% | 54.3% | 2.0% |
| BB TEAM | 67.8% | 11.8% | 56.0% | 3.3% |
| Falcons | 63.9% | 10.7% | 53.2% | 3.2% |
| NAVI | 50.2% | 6.7% | 43.5% | 6.6% |
| FUT | 47.0% | 4.8% | 42.1% | 8.1% |
| G2 | 39.5% | 3.2% | 36.2% | 11.1% |
| Nemiga | 34.8% | 3.2% | 31.6% | 13.7% |
| THE ONE | 21.0% | 1.6% | 19.4% | 22.2% |
| Legacy | 17.3% | 1.2% | 16.1% | 22.8% |
| NiP | 17.1% | 1.2% | 15.9% | 28.3% |
| Astralis | 10.6% | 0.8% | 9.8% | 37.0% |
| 100 Thieves | 8.3% | 0.7% | 7.6% | 37.9% |

## 模拟依据

按二阶段全部 33 场实际结果确定晋级种子。系列赛胜率综合两种估计，各占一半。一种使用 11 月 30 日 HLTV 积分与 12 月 1 日实时 VRS，另一种从 11 月 23 日实力出发，根据前两阶段 66 场已结束比赛的单图胜负更新队伍实力。[HLTV 世界排名](https://www.hltv.org/ranking/teams/2026/november/30) · [实时 VRS](https://www.hltv.org/valve-ranking/teams/2026/december/1) · [HLTV 赛事赛果](https://www.hltv.org/major/matches)

首轮有五场使用 12 月 1 日北京时间 22:37 同一报价方的双边 BO3 胜率，按双方隐含概率之和归一化。MOUZ 对 FUT 为 64.2%，Vitality 对 G2 为 73.8%，Spirit 对 Astralis 为 79.0%，BB TEAM 对 Nemiga 为 59.8%，Falcons 对 100 Thieves 为 67.0%。其余三场沿用实力模型。用 50,000 届模拟筛选候选卡，再用独立的 100,000 届估算整卡过线率。地图 BP 和单日状态会影响实际赛果。[首轮赛前报价](https://cs2odds.com/tournaments/pgl-major-singapore-2026)

从仓库根目录运行以下命令，可以复现上表和三张候选卡。

```bash
python3 main.py --stage 3 --stage3-snapshot --sims 50000 --pick-sims 100000 --candidates 4000 --seed 20261201
```
