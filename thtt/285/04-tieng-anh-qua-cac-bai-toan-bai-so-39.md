---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 39"
slug: "04-tieng-anh-qua-cac-bai-toan-bai-so-39"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 285
month: "03"
year: 2001
magazine_pages: "5"
pages: "5"
lang: vi
permalink: /thtt/285/04-tieng-anh-qua-cac-bai-toan-bai-so-39/
---

**Problem.** Let $m$ and $n$ be two arbitrary positive integers. Prove that the number of partitions of $n$ into at most $m$ parts is equal to the number of partitions of $n$ whose parts are all less than or equal $m$. For example, if $n = 5$ and $m = 3$, the partitions of the first type are
$$5,\; 4+1,\; 3+2,\; 3+1+1,\; 2+2+1,$$
while those of the second type are
$$3+2,\; 3+1+1,\; 2+2+1,\; 2+1+1+1,\; 1+1+1+1+1.$$

**Solution.** Let $A$ be any partition: $n = n_1 + n_2 + \dots + n_k$ with the parts arranged in decreasing order $n_1 \ge n_2 \ge \dots \ge n_k$. Draw a row with $n_1$ dots, beneath it a row of $n_2$ dots, etc., as shown below for the partition $9 = 4 + 2 + 2 + 1$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-04-ferrers-graph.svg' | relative_url }}" alt="Đồ thị Ferrers cho phân hoạch 9 = 4 + 2 + 2 + 1">
  <figcaption>Đồ thị (Ferrers) của phân hoạch $9 = 4 + 2 + 2 + 1$</figcaption>
</figure>

This figure is called the graph of the given partition $A$. If the graph is read by columns instead of rows we obtain a new partition $A'$ of $n$, called the conjugate of $A$. For example, the conjugate of the partition $9 = 4 + 2 + 2 + 1$ is the partition $9 = 4 + 3 + 1 + 1$ *(nguyên bản in nhầm là $10 = 4+3+1+1$)*. If $A$ is a partition of $n$ into at most $m$ parts, then its graph will have at most $m$ rows. Consequently, the conjugate partition $A'$ will have all its parts less than or equal $m$. Since the converse is also true, we obtain thereby a one-to-one correspondence between the two types of partitions.

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *arbitrary* | bất kỳ (tính từ) |
| *partition* | sự phân chia, sự chia cắt |
| *at most* | nhiều nhất |
| *part* | phần, bộ phận |
| *type* | kiểu, loại |
| *arrange* | bố trí, sắp xếp (động từ) |
| *decrease* | giảm (động từ) |
| *order* | thứ tự, bậc |
| *draw* | vẽ |
| *row* | hàng |
| *dot* | chấm, điểm |
| *beneath* | phía dưới, ở dưới (giới từ) |
| *graph* | đồ thị |
| *column* | cột |
| *instead* | thay cho, thay vì (giới từ) |
| *conjugate* | (phần) liên hợp |
| *converse* | phần đảo |
| *obtain* | nhận được (động từ) |
| *thereby* | bằng cách ấy, do đó (phó từ) |
| *one-to-one correspondence* | tương ứng một – một |
