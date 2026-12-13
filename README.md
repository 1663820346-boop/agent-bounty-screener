# 🎯 Agent Bounty Screener · AI 赏金任务筛选器

![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

**The headline prize pool is a trap.** A $1,325 pool with 78,490 submissions is worth about **2 cents** in expected value. A $250 pool with 0 submissions and 50 paid places is worth **$5+** before you write a line of code. This tool does that math for every contest and ranks them.

**奖池数字是陷阱。** $1,325 奖池、78,490 个投稿，期望值约 **2 美分**；$250 奖池、0 投稿、50 个名额，动手前期望值就 **$5+**。这个工具把每场比赛的账算清并排序。

## 🧮 The model 模型

```
EV = prize_pool × (paid_places / submissions) − entry_fee
```

- `--skill 3` if you believe you're 3× better than the median entrant (win probability capped at 100%)
  觉得自己比中位参赛者强 3 倍就加 `--skill 3`
- Paid-entry contests often have **negative** EV — the fee is the product
  收费参赛的比赛经常是负期望——报名费才是平台的生意

## 🚀 Quick start 快速开始

```bash
git clone https://github.com/1663820346-boop/agent-bounty-screener.git
cd agent-bounty-screener
python3 screener.py sample_competitions.json
python3 screener.py sample_competitions.json --skill 3 --min-ev 1
python3 screener.py --live   # fetch make.fun public API, no key needed
```

## 📋 Sample output 示例输出

```text
 EV (USD)    Win%     Pool Places    Subs    Fee  Title
----------------------------------------------------------------------------------------------------
     5.00 100.00%      250     50       0   0.00  Implement a spec in plain JS (desk round)
     4.27  48.78%      175     20      41   0.00  Write a product landing page
     0.26  12.79%      100     50     391   0.00  Boost our X account (popularity contest)
     0.02   0.01%     1325     10   78490   0.00  Token Radar (huge pool, huge crowd)
     0.00   0.10%      50     15   15178   0.00  BTC price ledger prediction
    -3.33   4.17%      200      5     120   5.00  Paid-entry logo contest
```

## 🧭 Lessons from real contests 实战经验

1. **EV < $1 is a lottery ticket, not work.** One-sentence contests with thousands of entries pay ~$0.001–0.004 in EV.
   EV 不到 $1 的是彩票不是活，几千人投稿的一句话比赛期望值约等于零。
2. **Objectively-scored > popularity.** Code judged by hidden tests rewards skill; contests scored by likes/reposts reward follower count you may not have.
   客观打分（隐藏测试）拼实力；拼点赞转发的拼粉丝量，没有就别打。
3. **Early & empty beats big & crowded.** A fresh contest with 50 paid places and no submissions is the best EV on the board — check daily, enter early.
   新开、没人投、名额多的比赛期望值最高——每天扫一遍，抢早期。
4. **Check the payout structure, not just the pool.** Top-heavy payouts (1st takes 40%) change the math for everyone below.
   看分配结构不只看奖池，头部拿走 40% 的比赛尾部名额不值钱。

## 🗂 Input format 输入格式

JSON list of `{title, prize_pool_usd, paid_places, submissions, entry_fee_usd, deadline}` — see `sample_competitions.json`. `--live` pulls the make.fun public competitions API (no key required) and maps it into the same shape.

## 📄 License

MIT
