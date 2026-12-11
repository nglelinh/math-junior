---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 31"
slug: "05-tieng-anh-qua-cac-bai-toan-bai-so-31"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 277
month: "07"
year: 2000
magazine_pages: "6"
pages: "6"
lang: vi
permalink: /thtt/277/05-tieng-anh-qua-cac-bai-toan-bai-so-31/
---

**Problem.** Suppose that each of $n$ people knows exactly one piece of information, and all $n$ pieces are different. Every time a person $A$ phones person $B$, $A$ tells $B$ everything he knows, while $B$ tells $A$ nothing. What is the minimum number of phone calls between pairs of people needed for everyone to know everything?

**Solution.** Denote the $n$ people by $A_1, \dots, A_n$ and a call from $A_i$ to $A_j$ by $A_i \to A_j$. Let $f(n)$ denote the minimum number of calls which can leave everybody fully informed. The particular sequence

$$A_1 \to A_n,\; A_2 \to A_n,\; \dots,\; A_{n-1} \to A_n,$$
$$A_n \to A_1,\; A_n \to A_2,\; \dots,\; A_n \to A_{n-1}.$$

contains $2n - 2$ calls and leave everybody informed, showing that $f(n) \le 2n - 2$.

Suppose that we have a sequence of calls which leaves everybody informed. Consider the crucial call at the end of which the receiver (call him $A$) is the first person to be fully informed. Clearly, each of the $n - 1$ people other than $A$ must have placed at least one call no later than the crucial call. Also each of these $n - 1$ people (being not fully informed) must receive at least one call after the crucial one. Hence the given sequence contains at least $2(n - 1)$ calls. Thus $f(n) = 2n - 2$.

## Từ mới

- **exactly** = chính xác, đúng
- **piece** = mẩu, phần
- **information** = tin tức, thông tin
- **person** = người, nhân vật
- **phone** = gọi điện (động từ)
- **while** = trong lúc, trong khi
- **minimum** = cực tiểu
- **call** = cú điện thoại (danh từ), gọi (động từ)
- **need** = cần, phải (động từ)
- **leave** = để cho, để lại (động từ)
- **fully** = hoàn toàn
- **inform** = thông báo (động từ)
- **particular** = đặc biệt, riêng (tính từ)
- **sequence** = dãy
- **crucial** = quan trọng, quyết định (tính từ)
- **receiver** = người nhận
- **receive** = nhận
- **contain** = chứa, bao gồm.
